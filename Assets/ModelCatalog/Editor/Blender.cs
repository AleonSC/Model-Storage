using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using UnityEditor;
using UnityEngine;

namespace ModelCatalog
{
    /// <summary>Finds the local Blender install and runs blender_export.py in it.</summary>
    internal static class Blender
    {
        const string PathKey = "ModelCatalog.BlenderPath";
        const string Script = "Assets/ModelCatalog/Editor/blender_export.py";

        [Serializable]
        public sealed class Report
        {
            public string error = "";
            public List<string> warnings = new List<string>();
            public List<Texture> textures = new List<Texture>();
        }

        [Serializable]
        public sealed class Texture
        {
            public string file;
            public string kind; // color, data or normal
        }

        /// <summary>Path to the Blender executable, or null if there isn't one.</summary>
        public static string Executable
        {
            get
            {
                var chosen = EditorPrefs.GetString(PathKey);
                return File.Exists(chosen) ? chosen : InstalledCopies().FirstOrDefault(File.Exists);
            }
        }

        /// <summary>Lets the user pick Blender by hand. Returns false if they cancel.</summary>
        public static bool Locate()
        {
            var path = EditorUtility.OpenFilePanel("Locate Blender", "", Application.platform switch
            {
                RuntimePlatform.WindowsEditor => "exe",
                RuntimePlatform.OSXEditor => "app",
                _ => ""
            });
            if (path.EndsWith(".app"))
                path += "/Contents/MacOS/Blender";
            if (!File.Exists(path))
                return false;
            EditorPrefs.SetString(PathKey, path);
            return true;
        }

        /// <summary>Converts a .blend into <paramref name="outFolder"/>. Throws with a readable message on failure.</summary>
        public static Report Export(string blend, string outFolder, string name, bool archive, Func<bool> cancelled)
        {
            var blender = Executable ?? throw new InvalidOperationException("Blender was not found. Locate it in the import window.");
            Directory.CreateDirectory(outFolder);
            outFolder = Path.GetFullPath(outFolder);

            var log = Run(blender, new[]
            {
                "--background", "--factory-startup", "--disable-autoexec", Path.GetFullPath(blend),
                "--python", Path.GetFullPath(Script), "--", outFolder, name, archive ? "--archive" : ""
            }, cancelled);

            var reportPath = Path.Combine(outFolder, "report.json");
            if (!File.Exists(reportPath))
                throw new InvalidOperationException("Blender could not open the file.\n" + Tail(log));
            var report = JsonUtility.FromJson<Report>(File.ReadAllText(reportPath));
            File.Delete(reportPath);
            if (!string.IsNullOrEmpty(report.error))
                throw new InvalidOperationException(report.error);
            return report;
        }

        public static void Open(string blend) => Process.Start(new ProcessStartInfo
        {
            FileName = Executable,
            Arguments = Quote(Path.GetFullPath(blend)),
            UseShellExecute = false
        })?.Dispose();

        /// <summary>Runs a program to the end and returns everything it printed.</summary>
        internal static string Run(string program, IEnumerable<string> arguments, Func<bool> cancelled)
        {
            using var process = new Process();
            process.StartInfo = new ProcessStartInfo
            {
                FileName = program,
                Arguments = string.Join(" ", arguments.Where(a => a.Length > 0).Select(Quote)),
                UseShellExecute = false,
                CreateNoWindow = true,
                RedirectStandardOutput = true,
                RedirectStandardError = true
            };
            var log = new StringBuilder();
            DataReceivedEventHandler append = (_, e) =>
            {
                lock (log)
                    log.AppendLine(e.Data);
            };
            process.OutputDataReceived += append;
            process.ErrorDataReceived += append;
            process.Start();
            process.BeginOutputReadLine();
            process.BeginErrorReadLine();

            while (!process.WaitForExit(100))
            {
                if (!cancelled())
                    continue;
                process.Kill();
                throw new OperationCanceledException();
            }
            process.WaitForExit(); // Waits for the last output lines.
            lock (log)
                return log.ToString();
        }

        /// <summary>Usual install locations, newest version first.</summary>
        internal static IEnumerable<string> InstalledCopies()
        {
            foreach (var variable in new[] { "ProgramFiles", "ProgramFiles(x86)" })
            {
                var programs = Environment.GetEnvironmentVariable(variable);
                if (string.IsNullOrEmpty(programs))
                    continue;
                var foundation = Path.Combine(programs, "Blender Foundation");
                if (Directory.Exists(foundation))
                    foreach (var folder in Directory.GetDirectories(foundation).OrderByDescending(VersionOf))
                        yield return Path.Combine(folder, "blender.exe");
                yield return Path.Combine(programs, "Steam", "steamapps", "common", "Blender", "blender.exe");
            }

            yield return "/Applications/Blender.app/Contents/MacOS/Blender";

            foreach (var folder in (Environment.GetEnvironmentVariable("PATH") ?? "").Split(Path.PathSeparator))
            {
                yield return Path.Combine(folder, "blender");
                yield return Path.Combine(folder, "blender.exe");
            }
            yield return "/usr/bin/blender";
            yield return "/usr/local/bin/blender";
            yield return "/snap/bin/blender";
        }

        static Version VersionOf(string folder)
        {
            var match = Regex.Match(Path.GetFileName(folder), @"\d+\.\d+(\.\d+)?");
            return match.Success ? new Version(match.Value) : new Version();
        }

        static string Quote(string argument) => "\"" + argument.Replace("\"", "\\\"") + "\"";

        static string Tail(string log) =>
            string.Join("\n", log.Split('\n').Select(l => l.Trim()).Where(l => l.Length > 0).Reverse().Take(5).Reverse());
    }
}
