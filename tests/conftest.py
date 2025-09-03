import pytest
import tempfile
import os
from unittest.mock import Mock, AsyncMock
from pathlib import Path


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def mock_session():
    """Mock aiohttp ClientSession for API testing."""
    session = AsyncMock()
    return session


@pytest.fixture
def mock_response():
    """Mock aiohttp ClientResponse."""
    response = AsyncMock()
    response.status = 200
    response.json = AsyncMock(return_value={})
    response.text = AsyncMock(return_value="")
    return response


@pytest.fixture
def mock_tesla_config():
    """Mock Tesla API configuration."""
    return {
        "access_token": "test_token",
        "refresh_token": "test_refresh_token",
        "client_id": "test_client_id",
        "client_secret": "test_client_secret",
        "base_url": "https://fleet-api.prd.na.vn.cloud.tesla.com"
    }


@pytest.fixture
def sample_vehicle_data():
    """Sample vehicle data for testing."""
    return {
        "id": 12345,
        "vin": "5YJ3E1EA0JF000001",
        "display_name": "Test Vehicle",
        "state": "online",
        "vehicle_state": {
            "api_version": 7,
            "car_version": "2023.12.1.1",
            "locked": False
        },
        "charge_state": {
            "battery_level": 85,
            "charging_state": "Disconnected",
            "charge_limit_soc": 90
        },
        "climate_state": {
            "inside_temp": 22.0,
            "outside_temp": 15.0,
            "driver_temp_setting": 21.0
        }
    }


@pytest.fixture
def sample_energy_data():
    """Sample energy site data for testing."""
    return {
        "energy_site_id": 67890,
        "site_name": "Test Site",
        "installation_date": "2023-01-01T00:00:00Z",
        "live_status": "connected"
    }


@pytest.fixture(autouse=True)
def reset_env_vars():
    """Reset environment variables before each test."""
    original_env = os.environ.copy()
    yield
    os.environ.clear()
    os.environ.update(original_env)


@pytest.fixture
def mock_file_system(tmp_path):
    """Create a mock file system structure for testing."""
    test_files = {
        "config.json": '{"test": "data"}',
        "data.txt": "test data content"
    }
    
    for filename, content in test_files.items():
        (tmp_path / filename).write_text(content)
    
    return tmp_path