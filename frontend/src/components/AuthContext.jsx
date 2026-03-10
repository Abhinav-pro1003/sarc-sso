import { createContext, useContext, useState, useCallback } from "react";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [token, setToken] = useState(() => sessionStorage.getItem("pmp_token") || "");
  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(sessionStorage.getItem("pmp_user") || "null");
    } catch {
      return null;
    }
  });

  const login = useCallback((accessToken, userData) => {
    sessionStorage.setItem("pmp_token", accessToken);
    sessionStorage.setItem("pmp_user", JSON.stringify(userData));
    setToken(accessToken);
    setUser(userData);
  }, []);

  const logout = useCallback(() => {
    sessionStorage.removeItem("pmp_token");
    sessionStorage.removeItem("pmp_user");
    setToken("");
    setUser(null);
  }, []);

  return (
    <AuthContext.Provider value={{ token, user, isAuthed: Boolean(token), login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
