using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

namespace ModelCatalog
{
    /// <summary>Pieces shared by the catalog and import windows.</summary>
    internal static class CatalogUI
    {
        public static void AddStyles(VisualElement root) =>
            root.styleSheets.Add(AssetDatabase.LoadAssetAtPath<StyleSheet>("Assets/ModelCatalog/Editor/Catalog.uss"));

        /// <summary>A text field with a menu of values already in use, to keep spelling consistent.</summary>
        public static TextField SuggestField(VisualElement parent, string label, Func<IEnumerable<string>> suggestions)
        {
            var row = new VisualElement();
            row.AddToClassList("row");
            var field = new TextField(label);
            field.AddToClassList("grow");
            row.Add(field);

            Button button = null;
            button = new Button(() =>
            {
                var menu = new GenericMenu();
                foreach (var value in suggestions())
                    menu.AddItem(new GUIContent(value.Replace('/', '\u2215')), value == field.value, () => field.value = value);
                if (menu.GetItemCount() == 0)
                    menu.AddDisabledItem(new GUIContent("Nothing yet"));
                menu.DropDown(button.worldBound);
            }) { text = "\u25be", tooltip = "Pick an existing one" };
            row.Add(button);
            parent.Add(row);
            return field;
        }

        public static IEnumerable<string> Values(IEnumerable<ModelEntry> entries, Func<ModelEntry, string> field) =>
            entries.Select(field).Where(v => !string.IsNullOrEmpty(v))
                .Distinct(StringComparer.OrdinalIgnoreCase).OrderBy(v => v, StringComparer.OrdinalIgnoreCase);

        /// <summary>Calls <paramref name="dropped"/> with model files or folders dragged in from the OS.</summary>
        public static void AcceptDrops(VisualElement root, Action<string[]> dropped)
        {
            root.RegisterCallback<DragUpdatedEvent>(_ =>
            {
                if (DroppedModels().Length > 0)
                    DragAndDrop.visualMode = DragAndDropVisualMode.Copy;
            });
            root.RegisterCallback<DragPerformEvent>(_ =>
            {
                var paths = DroppedModels();
                if (paths.Length == 0)
                    return;
                DragAndDrop.AcceptDrag();
                dropped(paths);
            });
        }

        // Assets dragged from the Project window have relative paths and are already in Unity.
        static string[] DroppedModels() => DragAndDrop.paths
            .Where(p => Path.IsPathRooted(p) && (CatalogFiles.IsModel(p) || Directory.Exists(p)))
            .ToArray();

        /// <summary>Logs warnings and tells the user about anything that went wrong.</summary>
        public static void Report(ModelLibrary.Result result)
        {
            foreach (var warning in result.warnings)
                Debug.LogWarning("[Model Catalog] " + warning);
            foreach (var error in result.errors)
                Debug.LogError("[Model Catalog] " + error);
            if (result.warnings.Count + result.errors.Count == 0)
                return;

            const int shown = 8;
            var lines = result.errors.Select(e => "Failed: " + e).Concat(result.warnings).ToList();
            var text = string.Join("\n\n", lines.Take(shown));
            if (lines.Count > shown)
                text += $"\n\n…and {lines.Count - shown} more in the Console.";
            EditorUtility.DisplayDialog("Model Catalog", $"{result.imported.Count} imported.\n\n{text}", "OK");
        }
    }
}
