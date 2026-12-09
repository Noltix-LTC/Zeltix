package main

import (
	"fmt"
	"sort"
)

func CompileManifestArgs(m *ZeltixManifest) []string {
	args := append([]string{}, m.BuildFlags...)

	keys := make([]string, 0, len(m.Macros))
	for k := range m.Macros {
		keys = append(keys, k)
	}
	sort.Strings(keys)

	for _, k := range keys {
		args = append(args, fmt.Sprintf("-D%s=%s", k, m.Macros[k]))
	}
	return args
}

func PrintLockSummary(m *ZeltixManifest) {
	fmt.Printf("[Zeltix Manifest] %s v%s\n", m.Name, m.Version)
	fmt.Printf("Entry: %s | Dependencies: %d | Active Macros: %d\n",
		m.EntryFile, len(m.Dependencies), len(m.Macros))
}
