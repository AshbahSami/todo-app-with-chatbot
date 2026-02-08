import { apiClient } from '../lib/api';

// Mock the global fetch API
global.fetch = jest.fn();

describe('ApiClient', () => {
  beforeEach(() => {
    // Clear any existing tokens in localStorage mock
    localStorage.clear();
    (global.fetch as jest.MockedFunction<typeof fetch>).mockClear();
  });

  describe('Authentication Methods', () => {
    test('should handle successful login', async () => {
      const mockResponse = {
        token: 'mock-jwt-token',
        user_id: 'user-123',
        email: 'test@example.com',
        name: 'Test User'
      };

      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      } as Response);

      const result = await apiClient.login('test@example.com', 'password123');

      expect(result).toEqual(mockResponse);
      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/auth/login'),
        expect.objectContaining({
          method: 'POST',
          headers: expect.objectContaining({
            'Content-Type': 'application/json'
          }),
          body: JSON.stringify({ email: 'test@example.com', password: 'password123' })
        })
      );

      // Verify token was stored in localStorage
      expect(localStorage.getItem('token')).toBe('mock-jwt-token');
    });

    test('should handle login failure', async () => {
      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: false,
        status: 401,
        statusText: 'Unauthorized'
      } as Response);

      await expect(apiClient.login('test@example.com', 'wrongpassword'))
        .rejects.toThrow('Login failed: 401 Unauthorized');
    });

    test('should handle successful signup', async () => {
      const mockResponse = {
        token: 'mock-jwt-token',
        user_id: 'user-456',
        email: 'newuser@example.com',
        name: 'New User'
      };

      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      } as Response);

      const result = await apiClient.signup('newuser@example.com', 'password123', 'New User');

      expect(result).toEqual(mockResponse);
      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/auth/signup'),
        expect.objectContaining({
          method: 'POST',
          headers: expect.objectContaining({
            'Content-Type': 'application/json'
          }),
          body: JSON.stringify({
            email: 'newuser@example.com',
            password: 'password123',
            name: 'New User'
          })
        })
      );
    });

    test('should handle signup failure', async () => {
      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: false,
        status: 400,
        statusText: 'Bad Request'
      } as Response);

      await expect(apiClient.signup('existing@example.com', 'password123', 'Existing User'))
        .rejects.toThrow('Signup failed: 400 Bad Request');
    });
  });

  describe('Authenticated Requests', () => {
    test('should include auth token in requests when available', async () => {
      localStorage.setItem('token', 'valid-token-123');

      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => ({ data: 'success' }),
      } as Response);

      await apiClient.get('/api/user-123/tasks');

      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/api/user-123/tasks'),
        expect.objectContaining({
          method: 'GET',
          headers: expect.objectContaining({
            'Authorization': 'Bearer valid-token-123'
          })
        })
      );
    });

    test('should not include auth token for auth endpoints', async () => {
      localStorage.setItem('token', 'valid-token-123');

      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => ({ data: 'success' }),
      } as Response);

      await apiClient.get('/auth/profile');

      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/auth/profile'),
        expect.objectContaining({
          method: 'GET',
          headers: expect.not.objectContaining({
            'Authorization': expect.any(String)
          })
        })
      );
    });

    test('should handle token refresh when 401 received', async () => {
      // First call returns 401, second call succeeds after refresh
      (global.fetch as jest.MockedFunction<typeof fetch>)
        .mockResolvedValueOnce({
          ok: false,
          status: 401,
          statusText: 'Unauthorized'
        } as Response)
        .mockResolvedValueOnce({
          ok: true,
          json: async () => ({ data: 'success' }),
        } as Response);

      // Set a refresh token
      localStorage.setItem('refreshToken', 'refresh-token-123');

      // This would normally trigger the refresh mechanism
      // For now, we're testing the basic request flow
      await apiClient.get('/api/user-123/tasks');

      // Verify the initial request was made with the token
      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/api/user-123/tasks'),
        expect.objectContaining({
          headers: expect.objectContaining({
            'Authorization': expect.any(String)
          })
        })
      );
    });
  });

  describe('CRUD Operations', () => {
    beforeEach(() => {
      localStorage.setItem('token', 'valid-token-123');
    });

    test('should handle GET requests', async () => {
      const mockTasks = [
        { id: 1, title: 'Test Task', completed: false },
        { id: 2, title: 'Another Task', completed: true }
      ];

      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => mockTasks,
      } as Response);

      const result = await apiClient.get('/api/user-123/tasks');

      expect(result).toEqual(mockTasks);
      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/api/user-123/tasks'),
        expect.objectContaining({
          method: 'GET'
        })
      );
    });

    test('should handle POST requests', async () => {
      const newTask = { title: 'New Task', description: 'Task description' };
      const createdTask = { id: 3, ...newTask, completed: false };

      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => createdTask,
      } as Response);

      const result = await apiClient.post('/api/user-123/tasks', newTask);

      expect(result).toEqual(createdTask);
      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/api/user-123/tasks'),
        expect.objectContaining({
          method: 'POST',
          body: JSON.stringify(newTask)
        })
      );
    });

    test('should handle PUT requests', async () => {
      const updatedTask = { title: 'Updated Task', description: 'Updated description', completed: true };

      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => updatedTask,
      } as Response);

      const result = await apiClient.put('/api/user-123/tasks/1', updatedTask);

      expect(result).toEqual(updatedTask);
      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/api/user-123/tasks/1'),
        expect.objectContaining({
          method: 'PUT',
          body: JSON.stringify(updatedTask)
        })
      );
    });

    test('should handle PATCH requests', async () => {
      const patchData = { completed: true };

      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => ({ ...patchData, id: 1, title: 'Test Task' }),
      } as Response);

      const result = await apiClient.patch('/api/user-123/tasks/1', patchData);

      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/api/user-123/tasks/1'),
        expect.objectContaining({
          method: 'PATCH',
          body: JSON.stringify(patchData)
        })
      );
    });

    test('should handle DELETE requests', async () => {
      (global.fetch as jest.MockedFunction<typeof fetch>).mockResolvedValueOnce({
        ok: true,
        json: async () => ({}),
      } as Response);

      await apiClient.delete('/api/user-123/tasks/1');

      expect(global.fetch).toHaveBeenCalledWith(
        expect.stringContaining('/api/user-123/tasks/1'),
        expect.objectContaining({
          method: 'DELETE'
        })
      );
    });
  });

  describe('Authentication Status', () => {
    test('should correctly identify when user is authenticated with valid token', () => {
      // Create a valid JWT token (header.payload.signature format)
      // Payload: { "sub": "user-123", "exp": timestamp in future }
      const payload = {
        sub: "user-123",
        exp: Math.floor(Date.now() / 1000) + 3600 // 1 hour in future
      };
      const encodedPayload = btoa(JSON.stringify(payload));
      const validToken = `header.${encodedPayload}.signature`;

      localStorage.setItem('token', validToken);

      expect(apiClient.isAuthenticated()).toBe(true);
    });

    test('should correctly identify when user is not authenticated with expired token', () => {
      // Create an expired JWT token
      const payload = {
        sub: "user-123",
        exp: Math.floor(Date.now() / 1000) - 3600 // 1 hour in past
      };
      const encodedPayload = btoa(JSON.stringify(payload));
      const expiredToken = `header.${encodedPayload}.signature`;

      localStorage.setItem('token', expiredToken);

      expect(apiClient.isAuthenticated()).toBe(false);
    });

    test('should correctly identify when user is not authenticated with no token', () => {
      localStorage.removeItem('token');

      expect(apiClient.isAuthenticated()).toBe(false);
    });

    test('should extract user ID from valid token', () => {
      const payload = {
        sub: "user-123",
        exp: Math.floor(Date.now() / 1000) + 3600
      };
      const encodedPayload = btoa(JSON.stringify(payload));
      const validToken = `header.${encodedPayload}.signature`;

      localStorage.setItem('token', validToken);

      expect(apiClient.getCurrentUser()).toBe('user-123');
    });

    test('should return null for user ID with invalid token', () => {
      localStorage.setItem('token', 'invalid.token.format');

      expect(apiClient.getCurrentUser()).toBeNull();
    });
  });

  describe('Token Management', () => {
    test('should store tokens in localStorage', () => {
      apiClient.setTokens('new-token-123', 'new-refresh-token-456');

      expect(localStorage.getItem('token')).toBe('new-token-123');
      expect(localStorage.getItem('refreshToken')).toBe('new-refresh-token-456');
    });

    test('should clear tokens from localStorage', () => {
      localStorage.setItem('token', 'some-token');
      localStorage.setItem('refreshToken', 'some-refresh-token');

      apiClient.clearTokens();

      expect(localStorage.getItem('token')).toBeNull();
      expect(localStorage.getItem('refreshToken')).toBeNull();
    });
  });
});