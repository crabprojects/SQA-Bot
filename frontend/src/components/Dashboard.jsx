import React, { useState } from "react";
import axios from "axios";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const Dashboard = ({ stats, botStatus }) => {
  const [loading, setLoading] = useState(false);

  const handleBotControl = async (action) => {
    setLoading(true);
    try {
      await axios.post(`${API}/bot/${action}`);
      window.location.reload(); // Refresh to get updated status
    } catch (error) {
      console.error(`Error ${action} bot:`, error);
      alert(`Gagal ${action} bot`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <div className="px-4 py-6 sm:px-0">
        <div className="mb-8">
          <h2 className="text-3xl font-bold leading-tight text-gray-900 dark:text-white">
            Dashboard Admin Bot Telegram
          </h2>
          <p className="mt-2 text-sm text-gray-600 dark:text-gray-400">
            Kelola dan monitor bot Telegram internal divisi
          </p>
        </div>

        {/* Bot Control */}
        <div className="bg-white dark:bg-gray-800 overflow-hidden shadow rounded-lg mb-6 border border-gray-200 dark:border-gray-700">
          <div className="px-4 py-5 sm:p-6">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-lg leading-6 font-medium text-gray-900 dark:text-white">
                  Kontrol Bot
                </h3>
                <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
                  Start atau stop bot Telegram
                </p>
              </div>
              <div className="flex space-x-3">
                <button
                  onClick={() => handleBotControl("start")}
                  disabled={loading || botStatus === "running"}
                  className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 disabled:opacity-50 dark:focus:ring-offset-gray-800"
                >
                  {loading ? "Loading..." : "Start Bot"}
                </button>
                <button
                  onClick={() => handleBotControl("stop")}
                  disabled={loading || botStatus === "stopped"}
                  className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:opacity-50 dark:focus:ring-offset-gray-800"
                >
                  {loading ? "Loading..." : "Stop Bot"}
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Statistics */}
        {stats && (
          <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-5">
            <div className="bg-white dark:bg-gray-800 overflow-hidden shadow rounded-lg border border-gray-200 dark:border-gray-700">
              <div className="p-5">
                <div className="flex items-center">
                  <div className="flex-shrink-0">
                    <div className="w-8 h-8 bg-blue-500 rounded-md flex items-center justify-center">
                      <span className="text-white text-sm font-medium">👥</span>
                    </div>
                  </div>
                  <div className="ml-5 w-0 flex-1">
                    <dl>
                      <dt className="text-sm font-medium text-gray-500 dark:text-gray-400 truncate">
                        Total Users
                      </dt>
                      <dd className="text-lg font-medium text-gray-900 dark:text-white">
                        {stats.total_users}
                      </dd>
                    </dl>
                  </div>
                </div>
              </div>
            </div>

            <div className="bg-white dark:bg-gray-800 overflow-hidden shadow rounded-lg border border-gray-200 dark:border-gray-700">
              <div className="p-5">
                <div className="flex items-center">
                  <div className="flex-shrink-0">
                    <div className="w-8 h-8 bg-yellow-500 rounded-md flex items-center justify-center">
                      <span className="text-white text-sm font-medium">⏳</span>
                    </div>
                  </div>
                  <div className="ml-5 w-0 flex-1">
                    <dl>
                      <dt className="text-sm font-medium text-gray-500 dark:text-gray-400 truncate">
                        Menunggu Approval
                      </dt>
                      <dd className="text-lg font-medium text-gray-900 dark:text-white">
                        {stats.pending_users}
                      </dd>
                    </dl>
                  </div>
                </div>
              </div>
            </div>

            <div className="bg-white dark:bg-gray-800 overflow-hidden shadow rounded-lg border border-gray-200 dark:border-gray-700">
              <div className="p-5">
                <div className="flex items-center">
                  <div className="flex-shrink-0">
                    <div className="w-8 h-8 bg-green-500 rounded-md flex items-center justify-center">
                      <span className="text-white text-sm font-medium">✅</span>
                    </div>
                  </div>
                  <div className="ml-5 w-0 flex-1">
                    <dl>
                      <dt className="text-sm font-medium text-gray-500 dark:text-gray-400 truncate">
                        Approved
                      </dt>
                      <dd className="text-lg font-medium text-gray-900 dark:text-white">
                        {stats.approved_users}
                      </dd>
                    </dl>
                  </div>
                </div>
              </div>
            </div>

            <div className="bg-white dark:bg-gray-800 overflow-hidden shadow rounded-lg border border-gray-200 dark:border-gray-700">
              <div className="p-5">
                <div className="flex items-center">
                  <div className="flex-shrink-0">
                    <div className="w-8 h-8 bg-red-500 rounded-md flex items-center justify-center">
                      <span className="text-white text-sm font-medium">❌</span>
                    </div>
                  </div>
                  <div className="ml-5 w-0 flex-1">
                    <dl>
                      <dt className="text-sm font-medium text-gray-500 dark:text-gray-400 truncate">
                        Rejected
                      </dt>
                      <dd className="text-lg font-medium text-gray-900 dark:text-white">
                        {stats.rejected_users}
                      </dd>
                    </dl>
                  </div>
                </div>
              </div>
            </div>

            <div className="bg-white dark:bg-gray-800 overflow-hidden shadow rounded-lg border border-gray-200 dark:border-gray-700">
              <div className="p-5">
                <div className="flex items-center">
                  <div className="flex-shrink-0">
                    <div className="w-8 h-8 bg-gray-500 rounded-md flex items-center justify-center">
                      <span className="text-white text-sm font-medium">🚫</span>
                    </div>
                  </div>
                  <div className="ml-5 w-0 flex-1">
                    <dl>
                      <dt className="text-sm font-medium text-gray-500 dark:text-gray-400 truncate">
                        Blocked
                      </dt>
                      <dd className="text-lg font-medium text-gray-900 dark:text-white">
                        {stats.blocked_users}
                      </dd>
                    </dl>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Info Panel */}
        <div className="mt-8 bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800 rounded-lg p-6">
          <div className="flex">
            <div className="flex-shrink-0">
              <span className="text-blue-400 text-2xl">ℹ️</span>
            </div>
            <div className="ml-3">
              <h3 className="text-sm font-medium text-blue-800 dark:text-blue-300">
                Tentang Bot Telegram
              </h3>
              <div className="mt-2 text-sm text-blue-700 dark:text-blue-400">
                <p>Bot ini menyediakan akses ke data payload, YTD, dan file Excel untuk divisi internal.</p>
                <ul className="list-disc list-inside mt-2 space-y-1">
                  <li><strong>/start</strong> - Registrasi user baru</li>
                  <li><strong>/payload</strong> - Lihat total payload PUMA</li>
                  <li><strong>/ytd</strong> - Data YTD branch dan cities</li>
                  <li><strong>/ytdpuma</strong> - Data YTD PUMA spesifik</li>
                  <li><strong>/marsma</strong> - Download file Excel MARSMA</li>
                  <li><strong>/productivity</strong> - Summary rollout productivity</li>
                  <li><strong>/usomp3t</strong> - Download file Excel USO MP3T</li>
                </ul>
              </div>
            </div>
          </div>
        </div>

        {/* SQL Query Info Panel */}
        <div className="mt-6 bg-yellow-50 dark:bg-yellow-900/20 border border-yellow-200 dark:border-yellow-800 rounded-lg p-6">
          <div className="flex">
            <div className="flex-shrink-0">
              <span className="text-yellow-400 text-2xl">📝</span>
            </div>
            <div className="ml-3">
              <h3 className="text-sm font-medium text-yellow-800 dark:text-yellow-300">
                Update SQL Queries
              </h3>
              <div className="mt-2 text-sm text-yellow-700 dark:text-yellow-400">
                <p>Untuk menggunakan data asli, silakan update file SQL query di server:</p>
                <ul className="list-disc list-inside mt-2 space-y-1 font-mono text-xs">
                  <li><code>/app/backend/queries/total_payload.sql</code></li>
                  <li><code>/app/backend/queries/ytd_branch_cities.sql</code></li>
                  <li><code>/app/backend/queries/payload_ytd.sql</code></li>
                </ul>
                <p className="mt-2">Upload juga file Excel asli ke folder <code>/app/backend/marsma/</code> dan <code>/app/backend/uso/</code></p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;