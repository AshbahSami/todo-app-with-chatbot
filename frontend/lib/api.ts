import { JwtPayload } from '@/types/auth';

class ApiClient {
  private baseUrl: string;
  private token: string | null = null;
  private refreshToken: string | null = null;

  constructor() {
    // Use NEXT_PUBLIC_API_BASE_URL for the backend API
    this.baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

    // Load tokens from storage on initialization
    if (typeof window !== 'undefined') {
      this.token = localStorage.getItem('token');
      this.refreshToken = localStorage.getItem('refreshToken');
    }
  }

  setTokens(token: string, refreshToken?: string) {
    this.token = token;
    if (refreshToken) {
      this.refreshToken = refreshToken;
      localStorage.setItem('refreshToken', refreshToken);
    }
    localStorage.setItem('token', token);
  }

  clearTokens() {
    this.token = null;
    this.refreshToken = null;
    localStorage.removeItem('token');
    localStorage.removeItem('refreshToken');
  }

  private isTokenExpired(token: string): boolean {
    try {
      const payload = JSON.parse(atob(token.split('.')[1])) as JwtPayload;
      return payload.exp * 1000 < Date.now();
    } catch (error) {
      return true;
    }
  }

  private async refreshTokenIfNeeded(): Promise<boolean> {
    if (!this.refreshToken || this.isTokenExpired(this.refreshToken)) {
      this.clearTokens();
      return false;
    }

    try {
      // In a real implementation, you would call your refresh endpoint
      // const response = await fetch(`${this.baseUrl}/auth/refresh`, {
      //   method: 'POST',
      //   headers: { 'Content-Type': 'application/json' },
      //   body: JSON.stringify({ refreshToken: this.refreshToken })
      // });

      // if (response.ok) {
      //   const data = await response.json();
      //   this.setTokens(data.token, data.refreshToken);
      //   return true;
      // }

      // For now, we'll just return false to indicate token refresh failed
      return false;
    } catch (error) {
      console.error('Token refresh failed:', error);
      this.clearTokens();
      return false;
    }
  }

  async request(endpoint: string, options: RequestInit = {}) {
    // Check if the endpoint already includes the API base path (like /api/{user_id}/tasks)
    // If it does, don't prepend the baseUrl again
    let url;
    if (endpoint.startsWith('/api/')) {
      url = `${this.baseUrl}${endpoint}`;
    } else {
      url = `${this.baseUrl}${endpoint}`;
    }

    // Don't include Authorization header for auth endpoints
    const isAuthEndpoint = endpoint.startsWith('/auth/');

    // Add token to headers if available and not an auth endpoint
    const headers = {
      'Content-Type': 'application/json',
      ...(this.token && !this.isTokenExpired(this.token) && !isAuthEndpoint ? { Authorization: `Bearer ${this.token}` } : {}),
      ...options.headers,
    } as Record<string, string>;

    let response = await fetch(url, {
      ...options,
      headers,
    });

    // If we get a 401 and have a refresh token, try to refresh
    if (response.status === 401 && this.refreshToken) {
      const refreshed = await this.refreshTokenIfNeeded();
      if (refreshed) {
        // Retry the request with the new token
        const retryHeaders = {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${this.token}`,
          ...options.headers,
        };

        response = await fetch(url, {
          ...options,
          headers: retryHeaders,
        });
      }
    }

    return response;
  }

  async get<T>(endpoint: string) {
    const response = await this.request(endpoint, { method: 'GET' });
    if (!response.ok) {
      // Check if response is JSON before parsing
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        const errorData = await response.json();
        throw new Error(`${errorData.detail || `GET request failed: ${response.status} ${response.statusText}`}`);
      } else {
        // If not JSON, return status text
        throw new Error(`GET request failed: ${response.status} ${response.statusText}`);
      }
    }

    // Check if response is JSON before parsing
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.includes('application/json')) {
      return response.json() as Promise<T>;
    } else {
      // If response is not JSON, return as text or empty object
      const text = await response.text();
      try {
        return JSON.parse(text) as T;
      } catch {
        // If parsing fails, return the text as a fallback
        console.warn('Response was not JSON, returning as text:', text);
        return text as unknown as T;
      }
    }
  }

  async post<T>(endpoint: string, data?: any) {
    const response = await this.request(endpoint, {
      method: 'POST',
      body: data ? JSON.stringify(data) : undefined,
    });
    if (!response.ok) {
      // Check if response is JSON before parsing
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        const errorData = await response.json();
        throw new Error(`${errorData.detail || `POST request failed: ${response.status} ${response.statusText}`}`);
      } else {
        // If not JSON, return status text
        throw new Error(`POST request failed: ${response.status} ${response.statusText}`);
      }
    }

    // Check if response is JSON before parsing
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.includes('application/json')) {
      return response.json() as Promise<T>;
    } else {
      // If response is not JSON, return as text or empty object
      const text = await response.text();
      try {
        return JSON.parse(text) as T;
      } catch {
        // If parsing fails, return the text as a fallback
        console.warn('Response was not JSON, returning as text:', text);
        return text as unknown as T;
      }
    }
  }

  async put<T>(endpoint: string, data?: any) {
    const response = await this.request(endpoint, {
      method: 'PUT',
      body: data ? JSON.stringify(data) : undefined,
    });
    if (!response.ok) {
      // Check if response is JSON before parsing
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        const errorData = await response.json();
        throw new Error(`${errorData.detail || `PUT request failed: ${response.status} ${response.statusText}`}`);
      } else {
        // If not JSON, return status text
        throw new Error(`PUT request failed: ${response.status} ${response.statusText}`);
      }
    }

    // Check if response is JSON before parsing
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.includes('application/json')) {
      return response.json() as Promise<T>;
    } else {
      // If response is not JSON, return as text or empty object
      const text = await response.text();
      try {
        return JSON.parse(text) as T;
      } catch {
        // If parsing fails, return the text as a fallback
        console.warn('Response was not JSON, returning as text:', text);
        return text as unknown as T;
      }
    }
  }

  async patch<T>(endpoint: string, data?: any) {
    const response = await this.request(endpoint, {
      method: 'PATCH',
      body: data ? JSON.stringify(data) : undefined,
    });
    if (!response.ok) {
      // Check if response is JSON before parsing
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        const errorData = await response.json();
        throw new Error(`${errorData.detail || `PATCH request failed: ${response.status} ${response.statusText}`}`);
      } else {
        // If not JSON, return status text
        throw new Error(`PATCH request failed: ${response.status} ${response.statusText}`);
      }
    }

    // Check if response is JSON before parsing
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.includes('application/json')) {
      return response.json() as Promise<T>;
    } else {
      // If response is not JSON, return as text or empty object
      const text = await response.text();
      try {
        return JSON.parse(text) as T;
      } catch {
        // If parsing fails, return the text as a fallback
        console.warn('Response was not JSON, returning as text:', text);
        return text as unknown as T;
      }
    }
  }

  async delete<T>(endpoint: string) {
    const response = await this.request(endpoint, { method: 'DELETE' });
    if (!response.ok) {
      // Check if response is JSON before parsing
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        const errorData = await response.json();
        throw new Error(`${errorData.detail || `DELETE request failed: ${response.status} ${response.statusText}`}`);
      } else {
        // If not JSON, return status text
        throw new Error(`DELETE request failed: ${response.status} ${response.statusText}`);
      }
    }

    // For 204 No Content responses, don't try to parse JSON
    if (response.status === 204) {
      return {} as T; // Return an empty object cast to the expected type
    }

    // Check if response is JSON before parsing
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.includes('application/json')) {
      return response.json() as Promise<T>;
    } else {
      // If response is not JSON, return as text or empty object
      const text = await response.text();
      try {
        return JSON.parse(text) as T;
      } catch {
        // If parsing fails, return the text as a fallback
        console.warn('Response was not JSON, returning as text:', text);
        return text as unknown as T;
      }
    }
  }

  isAuthenticated(): boolean {
    return !!this.token && !this.isTokenExpired(this.token);
  }

  getToken(): string | null {
    return this.token;
  }

  getCurrentUser(): string | null {
    if (!this.token || this.isTokenExpired(this.token)) {
      return null;
    }

    try {
      // Decode JWT token to extract user information
      const payload = JSON.parse(atob(this.token.split('.')[1])) as JwtPayload;
      // The backend uses sub field to store user_id
      return payload.sub || payload.userId || payload.user_id || null;
    } catch (error) {
      console.error('Error decoding JWT token:', error);
      return null;
    }
  }

  // Authentication methods
  async login(email: string, password: string) {
    const response = await this.request('/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password }),
    });

    if (!response.ok) {
      // Check if response is JSON before parsing
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        const errorData = await response.json();
        // Handle specific error cases
        if (response.status === 401 && errorData.detail && errorData.detail.includes('Invalid credentials')) {
          throw new Error('Invalid email or password');
        }
        throw new Error(`${errorData.detail || `Login failed: ${response.status} ${response.statusText}`}`);
      } else {
        // If not JSON, return status text
        throw new Error(`Login failed: ${response.status} ${response.statusText}`);
      }
    }

    // Check if response is JSON before parsing
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.includes('application/json')) {
      const data = await response.json();
      this.setTokens(data.token);
      return data;
    } else {
      // If response is not JSON, return as text or empty object
      const text = await response.text();
      try {
        const data = JSON.parse(text);
        this.setTokens(data.token);
        return data;
      } catch {
        // If parsing fails, throw an error
        throw new Error(`Login response was not valid JSON: ${text}`);
      }
    }
  }

  async signup(email: string, password: string, name: string) {
    const response = await this.request('/auth/signup', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password, name }),
    });

    if (!response.ok) {
      // Check if response is JSON before parsing
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        const errorData = await response.json();
        // Handle specific error cases
        if (response.status === 400 && errorData.detail && errorData.detail.includes('already registered')) {
          throw new Error('Email already registered');
        }
        throw new Error(`${errorData.detail || `Signup failed: ${response.status} ${response.statusText}`}`);
      } else {
        // If not JSON, return status text
        throw new Error(`Signup failed: ${response.status} ${response.statusText}`);
      }
    }

    // Check if response is JSON before parsing
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.includes('application/json')) {
      const data = await response.json();
      this.setTokens(data.token);
      return data;
    } else {
      // If response is not JSON, return as text or empty object
      const text = await response.text();
      try {
        const data = JSON.parse(text);
        this.setTokens(data.token);
        return data;
      } catch {
        // If parsing fails, throw an error
        throw new Error(`Signup response was not valid JSON: ${text}`);
      }
    }
  }
}

export const apiClient = new ApiClient();