import React, { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../AuthContext";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const { login, authLoading, isAuthenticated } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    if (isAuthenticated) {
      navigate("/dashboard", { replace: true });
    }
  }, [isAuthenticated, navigate]);

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError("");

    const result = await login({ email, password });
    if (result.success) {
      navigate("/dashboard", { replace: true });
    } else {
      setError(result.error || "Invalid email or password.");
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-card">
        <h1>Food Delivery Login</h1>
        <p>Sign in to access your dashboard and order status.</p>

        <form onSubmit={handleSubmit}>
          <label>
            Email
            <input
              type="email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              placeholder="you@example.com"
              required
            />
          </label>

          <label>
            Password
            <input
              type="password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              placeholder="Enter your password"
              required
            />
          </label>

          {error && <div className="error">{error}</div>}

          <button type="submit" disabled={authLoading}>
            {authLoading ? "Signing in…" : "Sign In"}
          </button>
        </form>

        <div className="auth-help">
          <p>If your API is not ready yet, this page is wired for login once the backend endpoint exists.</p>
          <Link to="/restaurants">Browse restaurants</Link>
        </div>
      </div>
    </div>
  );
}

export default Login;
