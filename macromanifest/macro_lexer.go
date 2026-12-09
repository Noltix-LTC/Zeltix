package main

import (
	"encoding/json"
	"os"
)

func LoadManifest(filePath string) (*ZeltixManifest, error) {
	data, err := os.ReadFile(filePath)
	if err != nil {
		return nil, err
	}

	var manifest ZeltixManifest
	if err := json.Unmarshal(data, &manifest); err != nil {
		return nil, err
	}
	return &manifest, nil
}

func SaveManifest(filePath string, manifest ZeltixManifest) error {
	formatted, err := json.MarshalIndent(manifest, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filePath, formatted, 0644)
}
