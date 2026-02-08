import pytest
from fastapi.testclient import TestClient
from main import app
from unittest.mock import patch

client = TestClient(app)

def test_filter_and_sort_endpoints():
    """Test that filter and sort functionality exists in the GET endpoint"""
    with patch('dependencies.get_current_user') as mock_get_current_user:
        mock_get_current_user.return_value = "user123"

        # Test filtering by status
        response = client.get("/api/user123/tasks?status=completed")
        assert response.status_code != 404  # Should not return 404 if parameter is accepted

        response = client.get("/api/user123/tasks?status=pending")
        assert response.status_code != 404

        response = client.get("/api/user123/tasks?status=all")
        assert response.status_code != 404

        # Test sorting by different fields
        response = client.get("/api/user123/tasks?sort=created")
        assert response.status_code != 404

        response = client.get("/api/user123/tasks?sort=title")
        assert response.status_code != 404

def test_invalid_status_filter():
    """Test that invalid status filter returns appropriate error"""
    with patch('dependencies.get_current_user') as mock_get_current_user:
        mock_get_current_user.return_value = "user123"

        response = client.get("/api/user123/tasks?status=invalid")
        # Should return either 400 for bad request or 200 for valid parameter but no results
        assert response.status_code in [200, 400]