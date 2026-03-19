import { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [token, setToken] = useState(null);
  const [loginData, setLoginData] = useState({ username: '', password: '' });
  
  // Lista de reservas y estado de edición
  const [reservas, setReservas] = useState([]);
  const [isEditing, setIsEditing] = useState(false); // ¿Estamos creando o editando?

  const [formData, setFormData] = useState({
    id: '', nombre_sala: '', usuario: '', fecha: '', hora_inicio: '', hora_fin: '', proposito: ''
  });

  // --- CARGAR RESERVAS (READ) ---
  // Esto se ejecuta automáticamente cuando el 'token' cambia (al iniciar sesión)
  useEffect(() => {
    if (token) {
      fetchReservas();
    }
  }, [token]);

  const fetchReservas = async () => {
    try {
      const response = await fetch('http://127.0.0.1:8000/booking/rooms/', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (response.ok) {
        const data = await response.json();
        setReservas(data);
      }
    } catch (error) {
      console.error("Error al cargar reservas:", error);
    }
  };

  // --- MANEJADORES DE INPUTS ---
  const handleLoginChange = (e) => setLoginData({ ...loginData, [e.target.name]: e.target.value });
  const handleFormChange = (e) => setFormData({ ...formData, [e.target.name]: e.target.value });

  // --- INICIAR SESIÓN ---
  const handleLogin = async (e) => {
    e.preventDefault();
    const formBody = new URLSearchParams();
    formBody.append('username', loginData.username);
    formBody.append('password', loginData.password);

    try {
      const response = await fetch('http://127.0.0.1:8000/token', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: formBody
      });
      const result = await response.json();
      if (response.ok) {
        setToken(result.access_token);
      } else {
        alert("Error de login: " + result.detail);
      }
    } catch (error) {
      console.error("Error:", error);
    }
  };

  // --- CREAR O ACTUALIZAR (CREATE / UPDATE) ---
  const handleSubmitReserva = async (e) => {
    e.preventDefault();
    // Si estamos editando usamos PUT y la URL con el ID, si no, POST
    const url = isEditing 
      ? `http://127.0.0.1:8000/booking/rooms/${formData.id}` 
      : 'http://127.0.0.1:8000/booking/rooms/';
    
    const method = isEditing ? 'PUT' : 'POST';

    try {
      const response = await fetch(url, {
        method: method,
        headers: { 
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}` 
        },
        body: JSON.stringify({ ...formData, id: parseInt(formData.id) })
      });
      const result = await response.json();
      
      if (response.ok) {
        alert(result.mensaje);
        resetForm(); // Limpiamos el formulario
        fetchReservas(); // Recargamos la lista
      } else {
        alert("Error: " + (result.detalle || result.detail));
      }
    } catch (error) {
      console.error("Error conectando a la API:", error);
    }
  };

  // --- ELIMINAR (DELETE) ---
  const handleDelete = async (id) => {
    if (window.confirm(`¿Estás seguro de eliminar la reserva con ID ${id}?`)) {
      try {
        const response = await fetch(`http://127.0.0.1:8000/booking/rooms/${id}`, {
          method: 'DELETE',
          headers: { 'Authorization': `Bearer ${token}` }
        });
        if (response.ok) {
          fetchReservas(); // Recargamos la lista tras borrar
        } else {
          alert("Error al eliminar");
        }
      } catch (error) {
        console.error("Error:", error);
      }
    }
  };

  // --- PREPARAR FORMULARIO PARA EDITAR ---
  const handleEditClick = (reserva) => {
    setFormData(reserva); // Llenamos los inputs con los datos de la reserva
    setIsEditing(true);   // Cambiamos el modo a "Edición"
  };

  // --- LIMPIAR FORMULARIO ---
  const resetForm = () => {
    setFormData({ id: '', nombre_sala: '', usuario: '', fecha: '', hora_inicio: '', hora_fin: '', proposito: '' });
    setIsEditing(false);
  };

  return (
    <div className="dashboard-container">
      {!token ? (
        <div style={{ maxWidth: '400px', margin: 'auto' }}>
          <h2 className="form-title">Iniciar Sesión</h2>
          <form onSubmit={handleLogin} className="form-group">
            <input className="input-field" name="username" placeholder="Usuario (ej. juanito)" value={loginData.username} onChange={handleLoginChange} required />
            <input className="input-field" name="password" type="password" placeholder="Contraseña" value={loginData.password} onChange={handleLoginChange} required />
            <button type="submit" className="btn btn-primary">Entrar al Sistema</button>
          </form>
        </div>
      ) : (
        <div>
          <h2 className="form-title">Panel de Control de Reservas</h2>
          
          <div className="dashboard-grid">
            {/* COLUMNA IZQUIERDA: Lista de Reservas */}
            <div>
              <h3>Tus Reservas ({reservas.length})</h3>
              <br />
              <div className="reservas-list">
                {reservas.length === 0 ? <p>No hay reservas registradas.</p> : null}
                
                {reservas.map((res) => (
                  <div key={res.id} className="reserva-card">
                    <h3>{res.nombre_sala}</h3>
                    <p><strong>ID:</strong> {res.id}</p>
                    <p><strong>Usuario:</strong> {res.usuario}</p>
                    <p><strong>Fecha:</strong> {res.fecha} ({res.hora_inicio} - {res.hora_fin})</p>
                    <div className="card-actions">
                      <button onClick={() => handleEditClick(res)} className="btn btn-edit">Editar</button>
                      <button onClick={() => handleDelete(res.id)} className="btn btn-danger">Borrar</button>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* COLUMNA DERECHA: Formulario */}
            <div>
              <h3>{isEditing ? `Editar Reserva #${formData.id}` : 'Nueva Reserva'}</h3>
              <br />
              <form onSubmit={handleSubmitReserva} className="form-group">
                {/* Si estamos editando, el ID no se debe poder cambiar */}
                <input className="input-field" name="id" type="number" placeholder="ID de Reserva" value={formData.id} onChange={handleFormChange} required disabled={isEditing} />
                <input className="input-field" name="nombre_sala" placeholder="Nombre de Sala" value={formData.nombre_sala} onChange={handleFormChange} required />
                <input className="input-field" name="usuario" placeholder="Tu Nombre" value={formData.usuario} onChange={handleFormChange} required />
                <input className="input-field" name="fecha" placeholder="Fecha (YYYY-MM-DD)" value={formData.fecha} onChange={handleFormChange} required />
                <input className="input-field" name="hora_inicio" placeholder="Hora Inicio (HH:MM)" value={formData.hora_inicio} onChange={handleFormChange} required />
                <input className="input-field" name="hora_fin" placeholder="Hora Fin (HH:MM)" value={formData.hora_fin} onChange={handleFormChange} required />
                <input className="input-field" name="proposito" placeholder="Propósito" value={formData.proposito} onChange={handleFormChange} />
                
                <button type="submit" className={isEditing ? "btn btn-warning" : "btn btn-success"}>
                  {isEditing ? 'Guardar Cambios' : 'Registrar Reserva'}
                </button>
                
                {/* Botón para cancelar edición y volver a crear nueva */}
                {isEditing && (
                  <button type="button" onClick={resetForm} className="btn" style={{ backgroundColor: '#999' }}>
                    Cancelar Edición
                  </button>
                )}
              </form>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;