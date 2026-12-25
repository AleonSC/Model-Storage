using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;

namespace ModelCatalog
{
    /// <summary>File and text helpers that don't need the Unity API.</summary>
    internal static class CatalogFiles
    {
        static readonly string[] ImageExtensions = { ".png", ".jpg", ".jpeg", ".tga", ".tif", ".tiff", ".psd", ".bmp", ".exr", ".hdr", ".dds" };
        static readonly Regex TextureFolder = new Regex("^(textures?|tex|materials?|maps?|images?)$", RegexOptions.IgnoreCase);

        static readonly EnumerationOptions Recursive = new EnumerationOptions
        {
            RecurseSubdirectories = true,
            IgnoreInaccessible = true
        };

        public static bool IsBlend(string path) => HasExtension(path, ".blend");

        public static bool IsModel(string path) => IsBlend(path) || HasExtension(path, ".fbx");

        /// <summary>Expands folders and drops FBX files that are just exports of a .blend beside them.</summary>
        public static List<string> FindModels(IEnumerable<string> paths)
        {
            var models = paths
                .SelectMany(p => Directory.Exists(p) ? Directory.EnumerateFiles(p, "*", Recursive) : new[] { p })
                .Where(p => IsModel(p) && File.Exists(p))
                .Select(Path.GetFullPath)
                .Distinct()
                .ToList();
            var blends = new HashSet<string>(models.Where(IsBlend).Select(WithoutExtension), StringComparer.OrdinalIgnoreCase);
            models.RemoveAll(p => !IsBlend(p) && blends.Contains(WithoutExtension(p)));
            models.Sort(StringComparer.OrdinalIgnoreCase);
            return models;
        }

        /// <summary>Finds the image files an FBX refers to, looking in its folder and in texture folders next to it.</summary>
        public static List<string> FindFbxTextures(string fbx)
        {
            var wanted = ImageNamesIn(File.ReadAllBytes(fbx));
            var found = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            if (wanted.Count == 0)
                return new List<string>();

            var folder = Directory.GetParent(Path.GetFullPath(fbx));
            var nearby = folder.EnumerateFiles("*", Recursive);
            if (folder.Parent != null)
                nearby = nearby.Concat(folder.Parent.EnumerateDirectories()
                    .Where(d => TextureFolder.IsMatch(d.Name))
                    .SelectMany(d => d.EnumerateFiles("*", Recursive)));

            foreach (var file in nearby)
                if (wanted.Contains(file.Name) && !found.ContainsKey(file.Name))
                    found.Add(file.Name, file.FullName);
            return found.Values.ToList();
        }

        /// <summary>Picks image file names out of raw bytes, so it works for binary and text FBX alike.</summary>
        static HashSet<string> ImageNamesIn(byte[] data)
        {
            const string separators = "\\/\"*:<>?|";
            var names = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
            for (var dot = Array.IndexOf(data, (byte)'.'); dot >= 0; dot = Array.IndexOf(data, (byte)'.', dot + 1))
            {
                foreach (var extension in ImageExtensions)
                {
                    if (dot + extension.Length > data.Length ||
                        !Encoding.ASCII.GetString(data, dot, extension.Length).Equals(extension, StringComparison.OrdinalIgnoreCase))
                        continue;
                    var start = dot;
                    while (start > 0 && data[start - 1] >= ' ' && separators.IndexOf((char)data[start - 1]) < 0)
                        start--;
                    names.Add(Encoding.UTF8.GetString(data, start, dot - start + extension.Length));
                }
            }
            return names;
        }

        /// <summary>Turns any text into a file name that works on every OS and that Unity won't ignore.</summary>
        public static string SafeName(string text, string fallback)
        {
            var name = Regex.Replace(text ?? "", @"[\x00-\x1F\\/:*?""<>|]", "_").Trim().TrimStart('.').TrimEnd('.', '~', ' ');
            return name.Length == 0 ? fallback : name;
        }

        public static string[] ParseTags(string text) =>
            (text ?? "").Split(',').Select(t => t.Trim()).Where(t => t.Length > 0)
                .Distinct(StringComparer.OrdinalIgnoreCase).ToArray();

        /// <summary>True when every word of the search appears somewhere in the fields.</summary>
        public static bool Matches(string search, params string[] fields)
        {
            var text = string.Join("\n", fields);
            return (search ?? "").Split((char[])null, StringSplitOptions.RemoveEmptyEntries)
                .All(word => text.IndexOf(word, StringComparison.OrdinalIgnoreCase) >= 0);
        }

        /// <summary>Copies a folder over another. Files for which <paramref name="include"/> is false are left out.</summary>
        public static void CopyFolder(string from, string to, Func<string, bool> include = null)
        {
            Directory.CreateDirectory(to);
            foreach (var file in Directory.GetFiles(from))
                if (include == null || include(file))
                    File.Copy(file, Path.Combine(to, Path.GetFileName(file)), true);
            foreach (var folder in Directory.GetDirectories(from))
                if (include == null || include(folder))
                    CopyFolder(folder, Path.Combine(to, Path.GetFileName(folder)), include);
        }

        static bool HasExtension(string path, string extension) =>
            string.Equals(Path.GetExtension(path), extension, StringComparison.OrdinalIgnoreCase);

        static string WithoutExtension(string path) =>
            Path.Combine(Path.GetDirectoryName(path) ?? "", Path.GetFileNameWithoutExtension(path));
    }
}
