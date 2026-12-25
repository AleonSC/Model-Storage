using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.UIElements;
using UnityEngine;
using UnityEngine.UIElements;

namespace ModelCatalog
{
    /// <summary>The catalog itself: a searchable grid of models with details for the selected one.</summary>
    public sealed class CatalogWindow : EditorWindow
    {
        const string LastProjectKey = "ModelCatalog.LastProject";
        const string AllGames = "All games";
        const string AllCategories = "All categories";
        const int CardWidth = 148; // Card size plus margins in Catalog.uss.
        const int CardHeight = 184;
        const int ScrollbarWidth = 24;

        [SerializeField] string search = "";
        [SerializeField] string game = AllGames;
        [SerializeField] string category = AllCategories;
        [SerializeField] ModelEntry selected;

        List<ModelEntry> entries = new List<ModelEntry>();
        List<ModelEntry> shown = new List<ModelEntry>();
        ToolbarSearchField searchField;
        DropdownField gameFilter, categoryFilter;
        ListView grid;
        Label message;
        ScrollView details;
        string detailsVersion;
        Editor preview;
        int columns = 1;

        [MenuItem("Window/Model Catalog")]
        static void Open() => GetWindow<CatalogWindow>("Model Catalog").minSize = new Vector2(640, 360);

        /// <summary>Opens the catalog with one model selected.</summary>
        internal static void Reveal(string cardPath)
        {
            Open();
            var window = GetWindow<CatalogWindow>();
            window.search = "";
            window.game = AllGames;
            window.category = AllCategories;
            window.selected = AssetDatabase.LoadAssetAtPath<ModelEntry>(cardPath);
            window.Reload();
        }

        void OnEnable()
        {
            AssetPreview.SetPreviewTextureCacheSize(512);
            EditorApplication.projectChanged += Reload;
        }

        void OnDisable()
        {
            EditorApplication.projectChanged -= Reload;
            DestroyImmediate(preview);
        }

        void CreateGUI()
        {
            CatalogUI.AddStyles(rootVisualElement);
            CatalogUI.AcceptDrops(rootVisualElement, ImportWindow.Open);

            var toolbar = new Toolbar();
            toolbar.Add(new ToolbarButton(() => ImportWindow.Open()) { text = "Import…" });
            gameFilter = new DropdownField();
            gameFilter.RegisterValueChangedCallback(e => { game = e.newValue; ApplyFilter(); });
            toolbar.Add(gameFilter);
            categoryFilter = new DropdownField();
            categoryFilter.RegisterValueChangedCallback(e => { category = e.newValue; ApplyFilter(); });
            toolbar.Add(categoryFilter);
            var gap = new VisualElement();
            gap.AddToClassList("toolbar-gap");
            toolbar.Add(gap);
            searchField = new ToolbarSearchField();
            searchField.AddToClassList("toolbar-search");
            searchField.RegisterValueChangedCallback(e => { search = e.newValue; ApplyFilter(); });
            toolbar.Add(searchField);
            rootVisualElement.Add(toolbar);

            message = new Label();
            message.AddToClassList("message");
            grid = new ListView
            {
                fixedItemHeight = CardHeight,
                selectionType = SelectionType.None,
                makeItem = MakeRow,
                bindItem = BindRow
            };
            grid.AddToClassList("grow");
            grid.RegisterCallback<GeometryChangedEvent>(_ =>
            {
                if (ColumnsThatFit() != columns)
                    FillGrid();
            });
            var left = new VisualElement();
            left.Add(message);
            left.Add(grid);
            details = new ScrollView();
            var split = new TwoPaneSplitView(1, 340, TwoPaneSplitViewOrientation.Horizontal);
            split.Add(left);
            split.Add(details);
            rootVisualElement.Add(split);

            // Unity renders thumbnails in the background, so keep asking until they arrive.
            grid.schedule.Execute(() => grid.Query<Card>().ForEach(card => card.LoadThumbnail())).Every(200);
            detailsVersion = null;
            Reload();
        }

        void Reload()
        {
            if (grid == null)
                return; // CreateGUI hasn't run yet; it calls Reload itself.
            entries = ModelLibrary.LoadAll();
            searchField.SetValueWithoutNotify(search);
            RefreshFilters();
            ShowDetails();
        }

        void RefreshFilters()
        {
            game = FillDropdown(gameFilter, AllGames, CatalogUI.Values(entries, e => e.game), game);
            category = FillDropdown(categoryFilter, AllCategories, CatalogUI.Values(entries, e => e.category), category);
            ApplyFilter();
        }

        static string FillDropdown(DropdownField dropdown, string all, IEnumerable<string> values, string current)
        {
            dropdown.choices = values.Prepend(all).ToList();
            var value = dropdown.choices.Contains(current) ? current : all;
            dropdown.SetValueWithoutNotify(value);
            return value;
        }

        void ApplyFilter()
        {
            shown = entries.Where(e =>
                (game == AllGames || string.Equals(e.game, game, StringComparison.OrdinalIgnoreCase)) &&
                (category == AllCategories || string.Equals(e.category, category, StringComparison.OrdinalIgnoreCase)) &&
                CatalogFiles.Matches(search, e.displayName, e.game, e.category, string.Join(" ", e.tags), e.notes)).ToList();

            message.text = entries.Count == 0 ? "Drop .blend files here to start the catalog." : "No models match.";
            message.style.display = shown.Count == 0 ? DisplayStyle.Flex : DisplayStyle.None;
            grid.style.display = shown.Count == 0 ? DisplayStyle.None : DisplayStyle.Flex;
            FillGrid();
        }

        // The grid is a list of rows, so only the rows on screen exist however many models there are.

        int ColumnsThatFit() => Mathf.Max(1, Mathf.FloorToInt((grid.layout.width - ScrollbarWidth) / CardWidth));

        void FillGrid()
        {
            columns = float.IsNaN(grid.layout.width) ? 1 : ColumnsThatFit();
            grid.itemsSource = Enumerable.Range(0, (shown.Count + columns - 1) / columns).ToList();
            grid.Rebuild();
        }

        static VisualElement MakeRow()
        {
            var row = new VisualElement();
            row.AddToClassList("grid-row");
            return row;
        }

        void BindRow(VisualElement row, int index)
        {
            while (row.childCount < columns)
                row.Add(new Card(Select));
            for (var i = 0; i < row.childCount; i++)
            {
                var card = (Card)row[i];
                var position = index * columns + i;
                card.Bind(i < columns && position < shown.Count ? shown[position] : null);
                card.MarkSelected(selected);
            }
        }

        void Select(ModelEntry entry)
        {
            selected = entry;
            grid.Query<Card>().ForEach(card => card.MarkSelected(selected));
            ShowDetails();
        }

        void ShowDetails()
        {
            // Reload runs after every save; leave the fields alone then, or typing would lose focus.
            var modelPath = selected == null ? "" : AssetDatabase.GetAssetPath(selected.model);
            var version = selected == null ? "" : AssetDatabase.GetAssetPath(selected) + AssetDatabase.GetAssetDependencyHash(modelPath);
            if (version == detailsVersion)
                return;
            detailsVersion = version;

            details.Clear();
            DestroyImmediate(preview);
            if (selected == null)
            {
                var hint = new Label("Select a model.");
                hint.AddToClassList("message");
                details.Add(hint);
                return;
            }

            var entry = selected;
            var panel = new VisualElement();
            panel.AddToClassList("panel");
            details.Add(panel);

            if (entry.model != null)
            {
                preview = Editor.CreateEditor(entry.model);
                var view = new IMGUIContainer(DrawPreview) { tooltip = "Drag to rotate" };
                view.AddToClassList("preview");
                panel.Add(view);
            }
            var stats = new Label(Describe(entry));
            stats.AddToClassList("stats");
            panel.Add(stats);

            var name = new TextField("Name");
            panel.Add(name);
            Edit(name, entry, entry.displayName, value => entry.displayName = value.Length > 0 ? value : entry.displayName);
            Edit(CatalogUI.SuggestField(panel, "Game", () => CatalogUI.Values(entries, e => e.game)),
                entry, entry.game, value => entry.game = value);
            Edit(CatalogUI.SuggestField(panel, "Category", () => CatalogUI.Values(entries, e => e.category)),
                entry, entry.category, value => entry.category = value);
            var tags = new TextField("Tags") { tooltip = "Separate with commas" };
            panel.Add(tags);
            Edit(tags, entry, string.Join(", ", entry.tags), value => entry.tags = CatalogFiles.ParseTags(value));
            var notes = new TextField("Notes") { multiline = true };
            notes.AddToClassList("notes");
            panel.Add(notes);
            Edit(notes, entry, entry.notes, value => entry.notes = value);

            var actions = new VisualElement();
            actions.AddToClassList("actions");
            panel.Add(actions);
            actions.Add(new Button(() => SendToProject(entry)) { text = "Send to Project…", tooltip = "Copy the model and its textures into another Unity project" });
            actions.Add(new Button(() =>
            {
                Selection.activeObject = entry.model;
                EditorGUIUtility.PingObject(entry.model);
            }) { text = "Show in Project Window" });
            if (ModelLibrary.SourceOf(entry) != null)
            {
                actions.Add(new Button(() =>
                {
                    if (HasBlender())
                        Blender.Open(ModelLibrary.SourceOf(entry));
                }) { text = "Open in Blender" });
                actions.Add(new Button(() =>
                {
                    if (HasBlender())
                        CatalogUI.Report(ModelLibrary.Rebuild(entry));
                }) { text = "Rebuild from Blender File", tooltip = "Use after saving changes in Blender" });
            }
            actions.Add(new Button(() => Delete(entry)) { text = "Delete…" });
        }

        void DrawPreview()
        {
            var area = GUILayoutUtility.GetRect(0, 10000, 0, 10000);
            if (preview != null && preview.HasPreviewGUI())
                preview.OnInteractivePreviewGUI(area, GUIStyle.none);
        }

        void Edit(TextField field, ModelEntry entry, string value, Action<string> set)
        {
            field.isDelayed = true; // Save when the field is left, not on every key.
            field.SetValueWithoutNotify(value);
            field.RegisterValueChangedCallback(e =>
            {
                if (entry == null)
                    return;
                set(e.newValue.Trim());
                EditorUtility.SetDirty(entry);
                AssetDatabase.SaveAssetIfDirty(entry);
                RefreshFilters();
            });
        }

        static string Describe(ModelEntry entry)
        {
            if (entry.model == null)
                return "The model file is missing.";

            long triangles = 0, vertices = 0;
            var materials = new HashSet<Material>();
            var bounds = new Bounds();
            var renderers = entry.model.GetComponentsInChildren<Renderer>(true);
            for (var i = 0; i < renderers.Length; i++)
            {
                var renderer = renderers[i];
                materials.UnionWith(renderer.sharedMaterials.Where(m => m != null));
                if (i == 0)
                    bounds = renderer.bounds;
                else
                    bounds.Encapsulate(renderer.bounds);

                var mesh = renderer is SkinnedMeshRenderer skinned ? skinned.sharedMesh
                    : renderer.TryGetComponent<MeshFilter>(out var filter) ? filter.sharedMesh : null;
                if (mesh == null)
                    continue;
                vertices += mesh.vertexCount;
                for (var sub = 0; sub < mesh.subMeshCount; sub++)
                    if (mesh.GetTopology(sub) == MeshTopology.Triangles)
                        triangles += mesh.GetIndexCount(sub) / 3;
            }
            var clips = AssetDatabase.LoadAllAssetsAtPath(AssetDatabase.GetAssetPath(entry.model))
                .OfType<AnimationClip>().Count(clip => !clip.name.StartsWith("__preview__"));

            var size = bounds.size;
            return $"{triangles:N0} tris · {vertices:N0} verts · {materials.Count} materials · {clips} animations\n" +
                   $"{size.x:0.##} × {size.y:0.##} × {size.z:0.##} m · imported {entry.importedOn}";
        }

        static bool HasBlender() => Blender.Executable != null || Blender.Locate();

        void SendToProject(ModelEntry entry)
        {
            var project = EditorUtility.OpenFolderPanel("Choose a Unity project folder", EditorPrefs.GetString(LastProjectKey), "");
            if (string.IsNullOrEmpty(project))
                return;
            if (!Directory.Exists(Path.Combine(project, "Assets")) || !Directory.Exists(Path.Combine(project, "ProjectSettings")))
            {
                EditorUtility.DisplayDialog("Model Catalog", "That folder isn't a Unity project. Pick the one that contains Assets and ProjectSettings.", "OK");
                return;
            }
            var target = ModelLibrary.TargetIn(project, entry);
            if (Path.GetFullPath(project) == Path.GetFullPath("."))
            {
                EditorUtility.DisplayDialog("Model Catalog", "That is this catalog. Pick the project that should receive the model.", "OK");
                return;
            }
            if (Directory.Exists(target) && !EditorUtility.DisplayDialog("Already in that project",
                    $"Overwrite {target} with the catalog's version?", "Overwrite", "Cancel"))
                return;

            ModelLibrary.Send(entry, project);
            EditorPrefs.SetString(LastProjectKey, project);
            ShowNotification(new GUIContent($"Sent to {Path.GetFileName(project)}"));
        }

        void Delete(ModelEntry entry)
        {
            if (!EditorUtility.DisplayDialog("Delete model", $"Move {entry.displayName}, its textures and its .blend to the trash?", "Delete", "Cancel"))
                return;
            ModelLibrary.Delete(entry);
            Select(null);
            Reload();
        }

        sealed class Card : VisualElement
        {
            readonly Image image = new Image { scaleMode = ScaleMode.ScaleToFit };
            readonly Label title = new Label();
            readonly Label subtitle = new Label();
            ModelEntry entry;

            public Card(Action<ModelEntry> clicked)
            {
                focusable = true; // Clicking a card then leaves, and so saves, any field being edited.
                AddToClassList("card");
                image.AddToClassList("card__image");
                title.AddToClassList("card__name");
                subtitle.AddToClassList("card__game");
                Add(image);
                Add(title);
                Add(subtitle);
                RegisterCallback<ClickEvent>(_ => clicked(entry));
            }

            public void Bind(ModelEntry newEntry)
            {
                entry = newEntry;
                visible = entry != null;
                image.image = null;
                if (entry == null)
                    return;
                title.text = tooltip = entry.displayName;
                subtitle.text = entry.game;
                LoadThumbnail();
            }

            public void MarkSelected(ModelEntry selected) =>
                EnableInClassList("card--selected", entry != null && entry == selected);

            public void LoadThumbnail()
            {
                if (entry != null && entry.model != null && image.image == null)
                    image.image = AssetPreview.GetAssetPreview(entry.model);
            }
        }
    }
}
