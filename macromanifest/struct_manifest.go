package main

type ZeltixManifest struct {
	Name         string            `json:"name"`
	Version      string            `json:"version"`
	EntryFile    string            `json:"entry_file"`
	Extension    string            `json:"extension"`
	Macros       map[string]string `json:"macros"`
	Dependencies map[string]string `json:"dependencies"`
	BuildFlags   []string          `json:"build_flags"`
}

func NewDefaultManifest(projectName string) ZeltixManifest {
	return ZeltixManifest{
		Name:      projectName,
		Version:   "0.1.0",
		EntryFile: "main.zltx",
		Extension: ".zltx",
		Macros: map[string]string{
			"DEBUG_MODE": "true",
			"MAX_NODES":  "1024",
		},
		Dependencies: make(map[string]string),
		BuildFlags:   []string{"--optimize", "--strict-syntax"},
	}
}
