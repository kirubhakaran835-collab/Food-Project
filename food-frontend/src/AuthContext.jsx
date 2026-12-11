import React, { createContext, useContext, useEffect, useState } from "react";
import API from "./components/Api";

const AuthContext = createContext();

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    const saved = localStorage.getItem("foodapp_user");
    return saved ? JSON.parse(saved) : null;
  });
  const [token, setToken] = useState(() => localStorage.getItem("foodapp_token") || null);
  const [authLoading, setAuthLoading] = useState(false);

  useEffect(() => {
    if (token) {
      API.defaults.headers.common.Authorization = `Bearer ${token}`;
    } else {
      delete API.defaults.headers.common.Authorization;
    }
  }, [token]);

  const getAxiosErrorMessage = (error) => {
    if (!error.response) {
      return error.message || `Network error: unable to reach API at ${process.env.REACT_APP_API_BASE_URL || "http://127.0.0.1:8000/"}`;
    }
    return (
      error.response?.data?.detail ||
      error.response?.data ||
      error.message ||
      "Login failed. Check your API or credentials."
    );
  };

  const login = async (credentials) => {
    setAuthLoading(true);
    try {
      const response = await API.post("auth/login/", credentials);
      const data = response.data;
      const tokenValue = data?.token || data?.access || data?.key || (typeof data === "string" ? data : null);

      if (tokenValue) {
        const authUser = data?.user ?? (data?.email ? { email: data.email } : { email: credentials.email });
        setUser(authUser);
        setToken(tokenValue);
        localStorage.setItem("foodapp_token", tokenValue);
        localStorage.setItem("foodapp_user", JSON.stringify(authUser));
        return { success: true };
      }

      return { success: false, error: "Invalid login response from server." };
    } catch (error) {
      console.error("Login error:", error);
      return {
        success: false,
        error: getAxiosErrorMessage(error),
      };
    } finally {
      setAuthLoading(false);
    }
  };

  const logout = () => {
    setUser(null);
    setToken(null);
    localStorage.removeItem("foodapp_token");
    localStorage.removeItem("foodapp_user");
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        token,
        login,
        logout,
        authLoading,
        isAuthenticated: Boolean(user),
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
