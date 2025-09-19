import React, { useState, useEffect } from "react";
import "./App.css";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import axios from "axios";
import Dashboard from "./components/Dashboard";
import UserManagement from "./components/UserManagement";
import BotLogs from "./components/BotLogs";

const Navigation = () => {
  const location = useLocation();
  const [darkMode, setDarkMode] = useState(false);

  const isActive = (path) => location.pathname === path;

  const toggleDarkMode = () => {
    setDarkMode(!darkMode);
    document.documentElement.classList.toggle('dark');
  };

  return (
    <nav className="bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center">
          <div className="flex space-x-8">
            <Link 
              to="/" 
              className={`border-b-2 py-4 px-1 text-sm font-medium ${
                isActive('/') 
                  ? 'border-blue-500 text-blue-600 dark:text-blue-400' 
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 dark:text-gray-400 dark:hover:text-gray-300'
              }`}
            >
              📊 Dashboard
            </Link>
            <Link 
              to="/users" 
              className={`border-b-2 py-4 px-1 text-sm font-medium ${
                isActive('/users') 
                  ? 'border-blue-500 text-blue-600 dark:text-blue-400' 
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 dark:text-gray-400 dark:hover:text-gray-300'
              }`}
            >
              👥 Manajemen User
            </Link>
            <Link 
              to="/logs" 
              className={`border-b-2 py-4 px-1 text-sm font-medium ${
                isActive('/logs') 
                  ? 'border-blue-500 text-blue-600 dark:text-blue-400' 
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 dark:text-gray-400 dark:hover:text-gray-300'
              }`}
            >
              📋 Log Aktivitas
            </Link>
          </div>
          <button
            onClick={toggleDarkMode}
            className="p-2 rounded-md text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-300"
          >
            {darkMode ? '☀️' : '🌙'}
          </button>
        </div>
      </div>
    </nav>
  );
};

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function App() {
  const [botStatus, setBotStatus] = useState("loading");
  const [stats, setStats] = useState(null);

  const fetchBotStatus = async () => {
    try {
      const response = await axios.get(`${API}/`);
      setBotStatus(response.data.bot_status);
    } catch (error) {
      console.error("Error fetching bot status:", error);
      setBotStatus("error");
    }
  };

  const fetchStats = async () => {
    try {
      const response = await axios.get(`${API}/bot/stats`);
      setStats(response.data);
    } catch (error) {
      console.error("Error fetching stats:", error);
    }
  };

  useEffect(() => {
    fetchBotStatus();
    fetchStats();
    
    // Refresh every 30 seconds
    const interval = setInterval(() => {
      fetchBotStatus();
      fetchStats();
    }, 30000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="min-h-screen bg-gray-50">
      <BrowserRouter>
        <div className="flex flex-col h-screen">
          {/* Header */}
          <header className="bg-white shadow-sm border-b">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="flex justify-between items-center py-4">
                <div className="flex items-center space-x-4">
                  <h1 className="text-2xl font-bold text-gray-900">
                    🤖 Bot Telegram Admin
                  </h1>
                  <div className="flex items-center space-x-2">
                    <div className={`w-3 h-3 rounded-full ${
                      botStatus === "running" ? "bg-green-500" : 
                      botStatus === "stopped" ? "bg-red-500" : "bg-yellow-500"
                    }`}></div>
                    <span className="text-sm text-gray-600">
                      Status: {botStatus === "running" ? "Aktif" : 
                              botStatus === "stopped" ? "Berhenti" : "Loading..."}
                    </span>
                  </div>
                </div>
                <div className="text-sm text-gray-500">
                  Admin: syahar
                </div>
              </div>
            </div>
          </header>

          {/* Navigation */}
          <nav className="bg-white border-b">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="flex space-x-8">
                <a href="/" className="border-b-2 border-blue-500 py-4 px-1 text-sm font-medium text-blue-600">
                  Dashboard
                </a>
                <a href="/users" className="border-b-2 border-transparent py-4 px-1 text-sm font-medium text-gray-500 hover:text-gray-700 hover:border-gray-300">
                  Manajemen User
                </a>
                <a href="/logs" className="border-b-2 border-transparent py-4 px-1 text-sm font-medium text-gray-500 hover:text-gray-700 hover:border-gray-300">
                  Log Aktivitas
                </a>
              </div>
            </div>
          </nav>

          {/* Main Content */}
          <main className="flex-1 overflow-y-auto">
            <Routes>
              <Route path="/" element={<Dashboard stats={stats} botStatus={botStatus} />} />
              <Route path="/users" element={<UserManagement />} />
              <Route path="/logs" element={<BotLogs />} />
            </Routes>
          </main>
        </div>
      </BrowserRouter>
    </div>
  );
}

export default App;