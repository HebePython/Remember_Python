"""
Unit tests for utils module.
"""

import pytest
import json
from pathlib import Path
from myapp.utils import ConfigManager, validate_email, format_filesize


class TestConfigManager:
    """Test cases for ConfigManager."""
    
    def test_default_config(self, tmp_path):
        """Test that default config is loaded when file doesn't exist."""
        config_file = tmp_path / "config.json"
        manager = ConfigManager(str(config_file))
        
        assert manager.get("app_name") == "MyApp"
        assert manager.get("version") == "0.1.0"
        assert manager.get("debug") is False
    
    def test_save_and_load(self, tmp_path):
        """Test saving and loading configuration."""
        config_file = tmp_path / "config.json"
        
        # Create and save config
        manager1 = ConfigManager(str(config_file))
        manager1.set("custom_key", "custom_value")
        manager1.save()
        
        # Load in new instance
        manager2 = ConfigManager(str(config_file))
        
        assert manager2.get("custom_key") == "custom_value"
    
    def test_get_with_default(self, tmp_path):
        """Test getting a value with a default."""
        config_file = tmp_path / "config.json"
        manager = ConfigManager(str(config_file))
        
        assert manager.get("nonexistent", "default") == "default"


class TestValidateEmail:
    """Test cases for email validation."""
    
    @pytest.mark.parametrize("email,expected", [
        ("user@example.com", True),
        ("test.user@domain.co.uk", True),
        ("invalid", False),
        ("@example.com", False),
        ("user@", False),
        ("", False),
        ("user@domain", False),  # No TLD
    ])
    def test_validate_email(self, email, expected):
        """Test email validation with various inputs."""
        assert validate_email(email) == expected


class TestFormatFilesize:
    """Test cases for file size formatting."""
    
    @pytest.mark.parametrize("size,expected", [
        (0, "0 B"),
        (500, "500 B"),
        (1024, "1.0 KB"),
        (1536, "1.5 KB"),
        (1048576, "1.0 MB"),
        (1572864, "1.5 MB"),
        (1073741824, "1.0 GB"),
        (1610612736, "1.5 GB"),
    ])
    def test_format_filesize(self, size, expected):
        """Test file size formatting."""
        assert format_filesize(size) == expected
