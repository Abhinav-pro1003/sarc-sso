import { useState } from "react";

export function Card({ title, children, className = "" }) {
  return (
    <div className={`card ${className}`}>
      {title && <h2 className="card-title">{title}</h2>}
      {children}
    </div>
  );
}

export function Input({ label, error, ...props }) {
  return (
    <div className="field">
      {label && <label className="field-label">{label}</label>}
      <input className={`input ${error ? "input-error" : ""}`} {...props} />
      {error && <span className="field-error">{error}</span>}
    </div>
  );
}

export function Textarea({ label, ...props }) {
  return (
    <div className="field">
      {label && <label className="field-label">{label}</label>}
      <textarea className="input" rows={3} {...props} />
    </div>
  );
}

export function Select({ label, options, ...props }) {
  return (
    <div className="field">
      {label && <label className="field-label">{label}</label>}
      <select className="input" {...props}>
        {options.map((o) => (
          <option key={o.value} value={o.value}>
            {o.label}
          </option>
        ))}
      </select>
    </div>
  );
}

export function Button({ variant = "primary", loading, children, ...props }) {
  return (
    <button className={`btn btn-${variant}`} disabled={loading || props.disabled} {...props}>
      {loading ? <span className="spinner" /> : children}
    </button>
  );
}

export function Alert({ type = "error", message, onClose }) {
  if (!message) return null;
  return (
    <div className={`alert alert-${type}`}>
      <span>{message}</span>
      {onClose && (
        <button className="alert-close" onClick={onClose}>
          ×
        </button>
      )}
    </div>
  );
}

export function Badge({ label, variant = "default" }) {
  return <span className={`badge badge-${variant}`}>{label}</span>;
}

export function EmptyState({ icon, message }) {
  return (
    <div className="empty-state">
      <div className="empty-icon">{icon}</div>
      <p>{message}</p>
    </div>
  );
}

export function useForm(initial) {
  const [values, setValues] = useState(initial);
  const [errors, setErrors] = useState({});

  const set = (name) => (e) => {
    const value = e.target.type === "number" ? Number(e.target.value) : e.target.value;
    setValues((v) => ({ ...v, [name]: value }));
    setErrors((er) => ({ ...er, [name]: undefined }));
  };

  const reset = () => {
    setValues(initial);
    setErrors({});
  };

  return { values, set, errors, setErrors, reset };
}

export function useAsync() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const run = async (fn) => {
    setLoading(true);
    setError("");
    setSuccess("");
    try {
      const result = await fn();
      return result;
    } catch (e) {
      setError(e.message);
      throw e;
    } finally {
      setLoading(false);
    }
  };

  return { loading, error, success, setSuccess, setError, run };
}
