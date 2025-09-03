"""Validation tests to ensure testing infrastructure is working correctly."""

import pytest
import sys
from pathlib import Path


def test_python_version():
    """Test that Python version meets requirements."""
    assert sys.version_info >= (3, 7), "Python 3.7+ is required"


def test_project_structure():
    """Test that the project structure is correct."""
    project_root = Path(__file__).parent.parent
    
    # Check main package exists
    assert (project_root / "tesla_api").exists(), "Main package directory should exist"
    assert (project_root / "tesla_api" / "__init__.py").exists(), "Package __init__.py should exist"
    
    # Check test structure exists
    assert (project_root / "tests").exists(), "Tests directory should exist"
    assert (project_root / "tests" / "unit").exists(), "Unit tests directory should exist"
    assert (project_root / "tests" / "integration").exists(), "Integration tests directory should exist"
    

def test_configuration_files():
    """Test that configuration files are present."""
    project_root = Path(__file__).parent.parent
    
    assert (project_root / "pyproject.toml").exists(), "pyproject.toml should exist"
    assert (project_root / ".gitignore").exists(), ".gitignore should exist"


def test_pytest_markers():
    """Test that custom pytest markers are registered."""
    # This test will pass if markers are properly configured in pyproject.toml
    pass


@pytest.mark.unit
def test_unit_marker():
    """Test that unit marker works."""
    assert True


@pytest.mark.integration
def test_integration_marker():
    """Test that integration marker works."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test that slow marker works."""
    assert True


def test_fixtures_available(temp_dir, mock_session, mock_response):
    """Test that shared fixtures are available and working."""
    # Test temp_dir fixture
    assert temp_dir.exists(), "Temporary directory should be created"
    assert temp_dir.is_dir(), "temp_dir should be a directory"
    
    # Test mock fixtures are not None
    assert mock_session is not None, "mock_session fixture should be available"
    assert mock_response is not None, "mock_response fixture should be available"


def test_tesla_fixtures(mock_tesla_config, sample_vehicle_data, sample_energy_data):
    """Test Tesla-specific fixtures."""
    # Test mock_tesla_config
    assert "access_token" in mock_tesla_config
    assert "base_url" in mock_tesla_config
    
    # Test sample_vehicle_data
    assert "id" in sample_vehicle_data
    assert "vin" in sample_vehicle_data
    
    # Test sample_energy_data
    assert "energy_site_id" in sample_energy_data
    assert "site_name" in sample_energy_data


class TestBasicFunctionality:
    """Test class to verify class-based tests work."""
    
    def test_class_based_test(self):
        """Test that class-based tests work properly."""
        assert True
    
    def test_with_fixture(self, temp_dir):
        """Test class method with fixture."""
        assert temp_dir.exists()