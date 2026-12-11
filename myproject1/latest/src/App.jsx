import React, { useState } from "react";
import axios from "axios";

function App() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState(null);
  const [message, setMessage] = useState(null);

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post("http://localhost:8000/app8/login/", {
        username,
        password,
      });
      // Django redirects after login, so you may need to handle session cookies
      setMessage("Login successful! Redirecting...");
      window.location.href = res.request.responseURL; // follow redirect
    } catch (err) {
      setError("Invalid username or password.");
    }
  };

  const handleSignup = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post("http://localhost:8000/app8/signup/", {
        username,
        password,
        password2: password,
        email: `${username}@example.com`,
        name: username,
        phone: "1234567890",
        address: "Default Address",
        role: "customer",
      });
      setMessage("Signup successful! Redirecting...");
      window.location.href = res.request.responseURL;
    } catch (err) {
      setError("Signup failed. Please check your details.");
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Food Delivery System</h1>

      <form onSubmit={handleLogin}>
        <h2>Login</h2>
        <input
          type="text"
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        /><br />
        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        /><br />
        <button type="submit">Login</button>
      </form>

      <form onSubmit={handleSignup} style={{ marginTop: "20px" }}>
        <h2>Signup</h2>
        <button type="submit">Quick Signup</button>
      </form>

      {error && <p style={{ color: "red" }}>{error}</p>}
      {message && <p style={{ color: "green" }}>{message}</p>}
    </div>
  );
}

export default App;
