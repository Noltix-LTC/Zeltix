package main

import (
	"errors"
	"fmt"
	"strings"
)

func ValidateManifest(m *ZeltixManifest) error {
	if strings.TrimSpace(m.Name) == "" {
		return errors.New("manifest error: project name cannot be empty")
	}

	if !strings.HasSuffix(m.EntryFile, ".zltx") && !strings.HasSuffix(m.EntryFile, ".zetx") {
		return fmt.Errorf("manifest error: invalid entry file '%s' (must end in .zltx or .zetx)", m.EntryFile)
	}

	for key, val := range m.Macros {
		if strings.ContainsAny(key, " \t\n;") {
			return fmt.Errorf("manifest error: illegal whitespace or semicolon in macro '%s'", key)
		}
		if val == "" {
			return fmt.Errorf("manifest error: macro '%s' has an empty value", key)
		}
	}
	return nil
}
