using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;

namespace ModelCatalog
{
    /// <summary>
    /// The stored models. Each one is a folder: Assets/Models/Game/Name/ with Name.fbx, Textures/,
    /// Name.asset (its catalog card) and Source~/Name.blend, which Unity ignores because of the "~".
    /// Textures used by several models of a game can live once in Assets/Models/Game/Shared Textures/.
    /// </summary>
    internal static class ModelLibrary
    {
        const string Root = "Assets/Models";
        const string Staging = "Temp/ModelCatalog";
        const string SharedTextures = "Shared Textures";

        public sealed class Item
        {
            public string file;
            public string name;
        }

        public sealed class Result
        {
            public readonly List<string> imported = new List<string>(); // Paths of the catalog cards.
            public readonly HashSet<string> sources = new HashSet<string>(); // Files they came from.
            public readonly List<string> warnings = new List<string>();
            public readonly List<string> errors = new List<string>();
            public bool cancelled;
        }

        /// <summary>One model on its way into the library. Folder and file are null until a new model gets a place.</summary>
        sealed class Job
        {
            public string source, name, game, folder, file;
            public bool archive, extractTextures;
            public List<Blender.Texture> newTextures = new List<Blender.Texture>();

            public string CardPath => $"{folder}/{file}.asset";
            public string ModelPath => $"{folder}/{file}.fbx";
        }

        public static List<ModelEntry> LoadAll()
        {
            if (!AssetDatabase.IsValidFolder(Root))
                return new List<ModelEntry>();
            var entries = AssetDatabase.FindAssets("t:" + nameof(ModelEntry), new[] { Root })
                .Select(guid => AssetDatabase.LoadAssetAtPath<ModelEntry>(AssetDatabase.GUIDToAssetPath(guid)))
                .Where(entry => entry != null)
                .OrderBy(entry => entry.displayName, StringComparer.OrdinalIgnoreCase)
                .ToList();
            foreach (var entry in entries.Where(e => e.model == null)) // A lost link: the model is still beside its card.
            {
                entry.model = AssetDatabase.LoadAssetAtPath<GameObject>($"{FolderOf(entry)}/{FileNameOf(entry)}.fbx");
                if (entry.model != null)
                    EditorUtility.SetDirty(entry);
            }
            return entries;
        }

        public static ModelEntry Find(IEnumerable<ModelEntry> entries, string game, string name) =>
            entries.FirstOrDefault(e => Same(e.game, game) && Same(e.displayName, name));

        /// <summary>Path of the stored .blend, or null if the model was imported from an FBX.</summary>
        public static string SourceOf(ModelEntry entry)
        {
            var path = $"{FolderOf(entry)}/Source~/{FileNameOf(entry)}.blend";
            return File.Exists(path) ? path : null;
        }

        /// <summary>Imports models. With <paramref name="replace"/>, a model of the same game and name is updated in place.</summary>
        public static Result Import(IEnumerable<Item> items, string game, string category, string[] tags, bool replace)
        {
            var replaceable = replace ? LoadAll() : new List<ModelEntry>();
            var jobs = new List<Job>();
            foreach (var item in items)
            {
                var job = new Job { source = item.file, name = item.name, game = game, archive = true };
                var existing = Find(replaceable, game, item.name);
                if (existing != null)
                {
                    replaceable.Remove(existing); // Two files with the same name must not overwrite each other.
                    job.folder = FolderOf(existing);
                    job.file = FileNameOf(existing);
                }
                jobs.Add(job);
            }
            return Run(jobs, category, tags);
        }

        /// <summary>Converts the stored .blend again, after it was edited.</summary>
        public static Result Rebuild(ModelEntry entry) => Run(new List<Job>
        {
            new Job
            {
                source = SourceOf(entry), name = entry.displayName, game = entry.game,
                folder = FolderOf(entry), file = FileNameOf(entry)
            }
        }, "", Array.Empty<string>());

        public static void Delete(ModelEntry entry) => AssetDatabase.MoveAssetToTrash(FolderOf(entry));

        /// <summary>Where the model goes in another Unity project.</summary>
        public static string TargetIn(string project, ModelEntry entry) =>
            Path.Combine(project, FolderOf(entry).Replace('/', Path.DirectorySeparatorChar));

        /// <summary>
        /// Copies the model and its textures into another Unity project. The .meta files go along so that
        /// sending it again later updates the model there without breaking references to it.
        /// </summary>
        public static void Send(ModelEntry entry, string project)
        {
            var from = FolderOf(entry);
            var to = TargetIn(project, entry);
            var card = Path.GetFileName(AssetDatabase.GetAssetPath(entry));
            CatalogFiles.CopyFolder(from, to, path =>
            {
                var file = Path.GetFileName(path);
                if (file == "Source~" || file == card || file == card + ".meta")
                    return false;
                // Keep import settings that were changed over there.
                return !file.EndsWith(".meta") || !File.Exists(Path.Combine(to, Path.GetRelativePath(from, path)));
            });

            // Textures it shares with other models are outside its folder.
            foreach (var path in AssetDatabase.GetDependencies(AssetDatabase.GetAssetPath(entry.model)))
            {
                if (!path.StartsWith(Root + "/") || path.StartsWith(from + "/"))
                    continue;
                var target = Path.Combine(project, path.Replace('/', Path.DirectorySeparatorChar));
                Directory.CreateDirectory(Path.GetDirectoryName(target));
                File.Copy(path, target, true);
                if (!File.Exists(target + ".meta"))
                    File.Copy(path + ".meta", target + ".meta");
            }
        }

        static Result Run(List<Job> jobs, string category, string[] tags)
        {
            var result = new Result();
            var converted = new List<Job>();
            try
            {
                for (var i = 0; i < jobs.Count && !result.cancelled; i++)
                {
                    var job = jobs[i];
                    var text = $"{job.name} ({i + 1}/{jobs.Count})";
                    var progress = (float)i / jobs.Count;
                    try
                    {
                        Convert(job, result, () => EditorUtility.DisplayCancelableProgressBar("Model Catalog", text, progress));
                        converted.Add(job);
                    }
                    catch (OperationCanceledException)
                    {
                        result.cancelled = true;
                    }
                    catch (Exception e)
                    {
                        result.errors.Add($"{job.name}: {e.Message}");
                    }
                }

                EditorUtility.DisplayProgressBar("Model Catalog", "Importing into Unity", 1);
                AssetDatabase.Refresh();
                foreach (var job in converted)
                    Register(job, category, tags, result);
                AssetDatabase.SaveAssets();
            }
            finally
            {
                EditorUtility.ClearProgressBar();
                if (Directory.Exists(Staging))
                    Directory.Delete(Staging, true);
            }
            return result;
        }

        /// <summary>Converts into a staging folder first, so a failed import leaves nothing behind.</summary>
        static void Convert(Job job, Result result, Func<bool> cancelled)
        {
            if (cancelled())
                throw new OperationCanceledException();
            if (job.folder == null)
                ReserveFolder(job);

            var staging = $"{Staging}/{Guid.NewGuid():N}";
            var textures = new List<Blender.Texture>();
            if (CatalogFiles.IsBlend(job.source))
            {
                var report = Blender.Export(job.source, staging, job.file, job.archive, cancelled);
                result.warnings.AddRange(report.warnings.Select(w => $"{job.name}: {w}"));
                textures = report.textures;
                if (job.source.StartsWith(job.folder + "/")) // Rebuilding: its materials already use the shared textures.
                    textures = textures.Where(t => !DropShared($"{staging}/Textures/{t.file}", job.folder)).ToList();
            }
            else
            {
                Directory.CreateDirectory($"{staging}/Textures");
                File.Copy(job.source, $"{staging}/{job.file}.fbx");
                foreach (var path in CatalogFiles.FindFbxTextures(job.source))
                {
                    var file = Path.GetFileName(path);
                    File.Copy(path, $"{staging}/Textures/{file}");
                    textures.Add(new Blender.Texture { file = file, kind = "color" });
                }
                job.extractTextures = textures.Count == 0;
                if (job.extractTextures)
                    Directory.Delete($"{staging}/Textures");
            }

            job.newTextures = textures.Where(t => !File.Exists($"{job.folder}/Textures/{t.file}")).ToList();
            CatalogFiles.CopyFolder(staging, job.folder);
        }

        /// <summary>Removes a converted texture if the game's shared textures already have it.</summary>
        static bool DropShared(string texture, string modelFolder)
        {
            var shared = $"{Path.GetDirectoryName(modelFolder)}/{SharedTextures}/{Path.GetFileName(texture)}";
            if (!File.Exists(shared) || !File.ReadAllBytes(shared).SequenceEqual(File.ReadAllBytes(texture)))
                return false;
            File.Delete(texture);
            var folder = Path.GetDirectoryName(texture);
            if (!Directory.EnumerateFileSystemEntries(folder).Any())
                Directory.Delete(folder);
            return true;
        }

        /// <summary>Finishes a model once Unity has imported its files: texture settings and catalog card.</summary>
        static void Register(Job job, string category, string[] tags, Result result)
        {
            foreach (var texture in job.newTextures.Where(t => t.kind != "color"))
            {
                if (!(AssetImporter.GetAtPath($"{job.folder}/Textures/{texture.file}") is TextureImporter importer))
                    continue;
                if (texture.kind == "normal")
                    importer.textureType = TextureImporterType.NormalMap;
                else
                    importer.sRGBTexture = false;
                importer.SaveAndReimport();
            }

            if (job.extractTextures && AssetImporter.GetAtPath(job.ModelPath) is ModelImporter fbx && fbx.ExtractTextures(job.folder))
            {
                AssetDatabase.Refresh();
                AssetDatabase.ImportAsset(job.ModelPath, ImportAssetOptions.ForceUpdate);
            }

            var entry = AssetDatabase.LoadAssetAtPath<ModelEntry>(job.CardPath);
            if (entry == null)
            {
                entry = ScriptableObject.CreateInstance<ModelEntry>();
                entry.displayName = job.name;
                entry.game = job.game;
                entry.category = category;
                entry.tags = tags;
                AssetDatabase.CreateAsset(entry, job.CardPath);
            }
            entry.importedOn = DateTime.Now.ToString("yyyy-MM-dd");
            entry.model = AssetDatabase.LoadAssetAtPath<GameObject>(job.ModelPath);
            if (entry.model == null)
                result.warnings.Add($"{job.name}: Unity could not read the converted model.");
            EditorUtility.SetDirty(entry);
            result.imported.Add(job.CardPath);
            result.sources.Add(job.source);
        }

        static void ReserveFolder(Job job)
        {
            var parent = $"{Root}/{CatalogFiles.SafeName(job.game, "Unsorted")}";
            var file = CatalogFiles.SafeName(job.name, "Model");
            var suffix = "";
            for (var i = 2; Directory.Exists($"{parent}/{file}{suffix}"); i++)
                suffix = " " + i;
            job.name += suffix;
            job.file = file + suffix;
            job.folder = $"{parent}/{job.file}";
        }

        static string FolderOf(ModelEntry entry) => Path.GetDirectoryName(AssetDatabase.GetAssetPath(entry)).Replace('\\', '/');

        static string FileNameOf(ModelEntry entry) => Path.GetFileNameWithoutExtension(AssetDatabase.GetAssetPath(entry));

        static bool Same(string a, string b) => string.Equals(a, b, StringComparison.OrdinalIgnoreCase);
    }
}
