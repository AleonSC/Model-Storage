using System;
using UnityEngine;

namespace ModelCatalog
{
    /// <summary>Catalog card for one model. Lives next to the model it describes.</summary>
    public sealed class ModelEntry : ScriptableObject
    {
        public string displayName = "";
        public string game = "";
        public string category = "";
        public string[] tags = Array.Empty<string>();
        [TextArea] public string notes = "";
        public string importedOn = "";
        public GameObject model;
    }
}
