export interface User {
  id: string;
  email: string;
  name?: string;
  createdAt: string;
  updatedAt: string;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface SignupData {
  email: string;
  password: string;
  name?: string;
}

export interface AuthResponse {
  user: User;
  token: string;
  refreshToken?: string;
}

export interface JwtPayload {
  userId?: string;
  user_id?: string;
  sub?: string;  // Standard JWT subject field
  email?: string;
  exp: number;
  iat: number;
}