import React, { useState, useEffect } from "react";
import axios from "axios";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const BotLogs = () => {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchLogs = async () => {
    try {
      const response = await axios.get(`${API}/bot/logs`);
      setLogs(response.data);
    } catch (error) {
      console.error("Error fetching logs:", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLogs();
    
    // Auto refresh every 10 seconds
    const interval = setInterval(fetchLogs, 10000);
    return () => clearInterval(interval);
  }, []);

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleString('id-ID', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit'
    });
  };

  const getActionIcon = (action) => {
    switch (action) {
      case "start_command":
        return "🚀";
      case "registration":
        return "📝";
      case "ytd":
        return "📊";
      case "ytdpuma":
        return "📊";
      case "payload":
        return "💾";
      case "marsma":
        return "📄";
      case "usomp3t":
        return "📄";
      case "productivity":
        return "📈";
      case "unauthorized_ytd":
      case "unauthorized_ytdpuma":
      case "unauthorized_payload":
      case "unauthorized_marsma":
      case "unauthorized_usomp3t":
      case "unauthorized_productivity":
        return "🚫";
      default:
        return "📋";
    }
  };

  const getActionName = (action) => {
    const actionNames = {
      "start_command": "Start Command",
      "registration": "User Registration",
      "ytd": "YTD Command",
      "ytdpuma": "YTD PUMA Command",
      "payload": "Payload Command",
      "marsma": "MARSMA File Download",
      "usomp3t": "USO MP3T File Download",
      "productivity": "Productivity Command",
      "unauthorized_ytd": "Unauthorized YTD Access",
      "unauthorized_ytdpuma": "Unauthorized YTD PUMA Access",
      "unauthorized_payload": "Unauthorized Payload Access",
      "unauthorized_marsma": "Unauthorized MARSMA Access",
      "unauthorized_usomp3t": "Unauthorized USO Access",
      "unauthorized_productivity": "Unauthorized Productivity Access"
    };
    return actionNames[action] || action;
  };

  const getActionColor = (action) => {
    if (action.startsWith("unauthorized_")) {
      return "text-red-600 bg-red-50";
    } else if (action === "registration") {
      return "text-blue-600 bg-blue-50";
    } else if (action === "start_command") {
      return "text-green-600 bg-green-50";
    }
    return "text-gray-600 bg-gray-50";
  };

  if (loading) {
    return (
      <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <div className="px-4 py-6 sm:px-0">
        <div className="flex justify-between items-center mb-6">
          <div>
            <h2 className="text-2xl font-bold leading-tight text-gray-900">
              Log Aktivitas Bot
            </h2>
            <p className="mt-1 text-sm text-gray-500">
              Monitoring aktivitas user dan bot secara real-time
            </p>
          </div>
          <button
            onClick={fetchLogs}
            className="inline-flex items-center px-4 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
          >
            🔄 Refresh
          </button>
        </div>

        <div className="bg-white shadow overflow-hidden sm:rounded-md">
          {logs.length > 0 ? (
            <ul className="divide-y divide-gray-200">
              {logs.map((log, index) => (
                <li key={index} className="px-6 py-4">
                  <div className="flex items-center space-x-4">
                    <div className="flex-shrink-0">
                      <span className="text-2xl">{getActionIcon(log.action)}</span>
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                          <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getActionColor(log.action)}`}>
                            {getActionName(log.action)}
                          </span>
                          <span className="text-sm text-gray-500">
                            Chat ID: {log.chat_id}
                          </span>
                        </div>
                        <div className="text-sm text-gray-500">
                          {formatDate(log.timestamp)}
                        </div>
                      </div>
                      {log.details && (
                        <div className="mt-1 text-sm text-gray-600">
                          {log.details}
                        </div>
                      )}
                    </div>
                  </div>
                </li>
              ))}
            </ul>
          ) : (
            <div className="text-center py-12">
              <span className="text-gray-500 text-lg">📋</span>
              <h3 className="mt-2 text-sm font-medium text-gray-900">Belum ada log aktivitas</h3>
              <p className="mt-1 text-sm text-gray-500">
                Log akan muncul setelah user mulai menggunakan bot.
              </p>
            </div>
          )}
        </div>

        {/* Live Update Indicator */}
        <div className="mt-4 flex items-center justify-center text-sm text-gray-500">
          <div className="flex items-center space-x-2">
            <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
            <span>Live monitoring - otomatis refresh setiap 10 detik</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default BotLogs;