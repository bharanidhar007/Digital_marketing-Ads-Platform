
import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home';
import Login from './pages/Login';
import Register from './pages/Register';
import CreateAd from './pages/CreateAd';
import Dashboard from './pages/Dashboard';
import AdDetail from './pages/AdDetail';
import Messaging from './pages/Messaging';

export default function App(){ 
  return (<Router>
    <div style={{padding:10}}>
      <nav><Link to="/">Home</Link> | <Link to="/create">Post Ad</Link> | <Link to="/dashboard">Dashboard</Link> | <Link to="/messages">Messages</Link></nav>
      <Routes>
        <Route path="/" element={<Home/>} />
        <Route path="/login" element={<Login/>} />
        <Route path="/register" element={<Register/>} />
        <Route path="/create" element={<CreateAd/>} />
        <Route path="/ad/:id" element={<AdDetail/>} />
        <Route path="/dashboard" element={<Dashboard/>} />
        <Route path="/messages" element={<Messaging/>} />
      </Routes>
    </div>
  </Router>)
}
