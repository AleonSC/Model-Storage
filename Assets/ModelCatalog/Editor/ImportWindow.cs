using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

namespace ModelCatalog
{
    /// <summary>Collects files plus the game, category and tags they share, then imports them.</summary>
    public sealed class ImportWindow : EditorWindow
    {
        readonly List<ModelLibrary.Item> items = new List<ModelLibrary.Item>();
        ScrollView list;
        TextField game, category, tags;
        VisualElement blenderMissing;
        Button import;

        internal static void Open(IEnumerable<string> paths = null)
        {
            var window = GetWindow<ImportWindow>(true, "Import Models");
            window.minSize = new Vector2(480, 420);
            if (paths != null)
                window.Add(paths);
        }

        void CreateGUI()
        {
            CatalogUI.AddStyles(rootVisualElement);
            CatalogUI.AcceptDrops(rootVisualElement, Add);
            var panel = new VisualElement();
            panel.AddToClassList("panel");
            panel.AddToClassList("grow");
            rootVisualElement.Add(panel);

            var buttons = new VisualElement();
            buttons.AddToClassList("row");
            buttons.Add(new Button(() => Add(new[] { EditorUtility.OpenFilePanelWithFilters("Add model", "", new[] { "Models", "blend,fbx" }) })) { text = "Add File…" });
            buttons.Add(new Button(() => Add(new[] { EditorUtility.OpenFolderPanel("Add every model in a folder", "", "") })) { text = "Add Folder…" });
            panel.Add(buttons);

            list = new ScrollView();
            list.AddToClassList("files");
            panel.Add(list);

            blenderMissing = new VisualElement();
            blenderMissing.Add(new HelpBox("Blender wasn't found on this computer. It is needed to import .blend files.", HelpBoxMessageType.Warning));
            blenderMissing.Add(new Button(() => { if (Blender.Locate()) Refresh(); }) { text = "Locate Blender…" });
            panel.Add(blenderMissing);

            game = CatalogUI.SuggestField(panel, "Game", () => CatalogUI.Values(ModelLibrary.LoadAll(), e => e.game));
            category = CatalogUI.SuggestField(panel, "Category", () => CatalogUI.Values(ModelLibrary.LoadAll(), e => e.category));
            tags = new TextField("Tags") { tooltip = "Separate with commas" };
            panel.Add(tags);

            import = new Button(Import);
            import.AddToClassList("actions");
            panel.Add(import);
            Refresh();
        }

        void Add(IEnumerable<string> paths)
        {
            foreach (var file in CatalogFiles.FindModels(paths.Where(p => !string.IsNullOrEmpty(p))))
                if (items.All(i => i.file != file))
                    items.Add(new ModelLibrary.Item { file = file, name = Path.GetFileNameWithoutExtension(file) });
            Refresh();
        }

        void Refresh()
        {
            if (list == null)
                return; // Files can arrive before CreateGUI has run.
            list.Clear();
            foreach (var item in items)
            {
                var row = new VisualElement();
                row.AddToClassList("row");
                var name = new TextField { value = item.name };
                name.AddToClassList("grow");
                name.RegisterValueChangedCallback(e => item.name = e.newValue);
                var path = new Label(item.file) { tooltip = item.file };
                path.AddToClassList("path");
                row.Add(name);
                row.Add(path);
                row.Add(new Button(() => { items.Remove(item); Refresh(); }) { text = "✕", tooltip = "Remove" });
                list.Add(row);
            }
            if (items.Count == 0)
            {
                var hint = new Label("Drop .blend or .fbx files, or whole folders, here.");
                hint.AddToClassList("message");
                list.Add(hint);
            }

            var needsBlender = items.Any(i => CatalogFiles.IsBlend(i.file)) && Blender.Executable == null;
            blenderMissing.style.display = needsBlender ? DisplayStyle.Flex : DisplayStyle.None;
            import.SetEnabled(items.Count > 0 && !needsBlender);
            import.text = items.Count == 1 ? "Import 1 Model" : $"Import {items.Count} Models";
        }

        void Import()
        {
            foreach (var item in items)
                item.name = string.IsNullOrWhiteSpace(item.name) ? Path.GetFileNameWithoutExtension(item.file) : item.name.Trim();

            var entries = ModelLibrary.LoadAll();
            var known = items.Where(i => ModelLibrary.Find(entries, GameName, i.name) != null).Select(i => i.name).Distinct().ToList();
            var replace = false;
            if (known.Count > 0)
            {
                var choice = EditorUtility.DisplayDialogComplex("Already in the catalog",
                    $"{GameName} already has: {string.Join(", ", known.Take(10))}{(known.Count > 10 ? "…" : "")}",
                    "Replace", "Cancel", "Keep Both");
                if (choice == 1)
                    return;
                replace = choice == 0;
            }

            var result = ModelLibrary.Import(items, GameName, category.value.Trim(), CatalogFiles.ParseTags(tags.value), replace);
            CatalogUI.Report(result);
            if (result.imported.Count > 0)
                CatalogWindow.Reveal(result.imported[0]);

            items.RemoveAll(i => result.sources.Contains(i.file)); // What's left failed or was cancelled.
            if (items.Count == 0)
                Close();
            else
                Refresh();
        }

        string GameName => string.IsNullOrWhiteSpace(game.value) ? "Unsorted" : game.value.Trim();
    }
}
