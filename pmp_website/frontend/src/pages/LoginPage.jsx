import { auth } from "../api/client.js";
import { useAuth } from "../components/AuthContext.jsx";
import { Card, Input, Button, Alert, useForm, useAsync } from "../components/ui.jsx";

export default function LoginPage({ onSwitchToRegister }) {
  const { login } = useAuth();
  const { values, set } = useForm({ username: "", password: "" });
  const { loading, error, run } = useAsync();

  const handleLogin = async () => {
    await run(async () => {
      const data = await auth.login(values);
      login(data.access, data.user);
    });
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter") handleLogin();
  };

  return (
    <div className="auth-page">
      <div className="auth-logo">
        <div className="logo-icon">S</div>
        <span>SARC PMP Portal</span>
      </div>

      <Card title="Sign In" className="auth-card">
        <p className="auth-sub">
          Login is handled by the centralized SARC authentication service.
        </p>

        <Alert type="error" message={error} />

        <Input
          label="Username"
          placeholder="Your username"
          value={values.username}
          onChange={set("username")}
          onKeyDown={handleKeyDown}
        />
        <Input
          label="Password"
          type="password"
          placeholder="Your password"
          value={values.password}
          onChange={set("password")}
          onKeyDown={handleKeyDown}
        />

        <Button loading={loading} onClick={handleLogin} style={{ width: "100%", marginTop: 8 }}>
          Sign In
        </Button>

        <p className="auth-switch">
          Don't have an account?{" "}
          <button className="link-btn" onClick={onSwitchToRegister}>
            Register
          </button>
        </p>
      </Card>

      <div className="sso-note">
        <span className="lock-icon">🔐</span> Powered by SARC Centralized SSO
      </div>
    </div>
  );
}
