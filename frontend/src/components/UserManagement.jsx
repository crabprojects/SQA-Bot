import React, { useState, useEffect } from "react";
import axios from "axios";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const UserManagement = () => {
  const [users, setUsers] = useState([]);
  const [pendingUsers, setPendingUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState({});

  const fetchUsers = async () => {
    try {
      const [allUsersResponse, pendingResponse] = await Promise.all([
        axios.get(`${API}/users`),
        axios.get(`${API}/users/pending`)
      ]);
      setUsers(allUsersResponse.data);
      setPendingUsers(pendingResponse.data);
    } catch (error) {
      console.error("Error fetching users:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleUserAction = async (chatId, action) => {
    setActionLoading(prev => ({ ...prev, [chatId]: true }));
    try {
      await axios.post(`${API}/users/${chatId}/action`, {
        action: action,
        admin_username: "syahar"
      });
      
      // Refresh data
      await fetchUsers();
      alert(`User berhasil ${action === "approve" ? "disetujui" : action === "reject" ? "ditolak" : "diblokir"}`);
    } catch (error) {
      console.error(`Error ${action} user:`, error);
      alert(`Gagal ${action} user`);
    } finally {
      setActionLoading(prev => ({ ...prev, [chatId]: false }));
    }
  };

  useEffect(() => {
    fetchUsers();
  }, []);

  const getStatusBadge = (status) => {
    switch (status) {
      case "approved":
        return <span className="px-2 py-1 text-xs font-semibold bg-green-100 text-green-800 rounded-full">✅ Approved</span>;
      case "pending":
        return <span className="px-2 py-1 text-xs font-semibold bg-yellow-100 text-yellow-800 rounded-full">⏳ Pending</span>;
      case "rejected":
        return <span className="px-2 py-1 text-xs font-semibold bg-red-100 text-red-800 rounded-full">❌ Rejected</span>;
      case "blocked":
        return <span className="px-2 py-1 text-xs font-semibold bg-gray-100 text-gray-800 rounded-full">🚫 Blocked</span>;
      default:
        return <span className="px-2 py-1 text-xs font-semibold bg-gray-100 text-gray-800 rounded-full">{status}</span>;
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleString('id-ID', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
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
        {/* Pending Users Section */}
        {pendingUsers.length > 0 && (
          <div className="mb-8">
            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 mb-4">
              <div className="flex">
                <div className="flex-shrink-0">
                  <span className="text-yellow-400 text-xl">⚠️</span>
                </div>
                <div className="ml-3">
                  <h3 className="text-sm font-medium text-yellow-800">
                    {pendingUsers.length} User Menunggu Persetujuan
                  </h3>
                  <p className="mt-1 text-sm text-yellow-700">
                    User berikut memerlukan persetujuan Anda untuk mengakses bot.
                  </p>
                </div>
              </div>
            </div>

            <div className="bg-white shadow overflow-hidden sm:rounded-md">
              <ul className="divide-y divide-gray-200">
                {pendingUsers.map((user) => (
                  <li key={user.chat_id} className="px-6 py-4">
                    <div className="flex items-center justify-between">
                      <div className="flex items-center">
                        <div className="flex-shrink-0 h-10 w-10">
                          <div className="h-10 w-10 rounded-full bg-gray-300 flex items-center justify-center">
                            <span className="text-sm font-medium text-gray-700">
                              {user.first_name ? user.first_name[0].toUpperCase() : '?'}
                            </span>
                          </div>
                        </div>
                        <div className="ml-4">
                          <div className="flex items-center">
                            <div className="text-sm font-medium text-gray-900">
                              {user.first_name} {user.last_name}
                            </div>
                            {user.username && (
                              <div className="ml-2 text-sm text-gray-500">
                                @{user.username}
                              </div>
                            )}
                          </div>
                          <div className="text-sm text-gray-500">
                            Chat ID: {user.chat_id} • Daftar: {formatDate(user.registered_at)}
                          </div>
                        </div>
                      </div>
                      <div className="flex items-center space-x-2">
                        {getStatusBadge(user.status)}
                        <button
                          onClick={() => handleUserAction(user.chat_id, "approve")}
                          disabled={actionLoading[user.chat_id]}
                          className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 disabled:opacity-50"
                        >
                          {actionLoading[user.chat_id] ? "..." : "Setujui"}
                        </button>
                        <button
                          onClick={() => handleUserAction(user.chat_id, "reject")}
                          disabled={actionLoading[user.chat_id]}
                          className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:opacity-50"
                        >
                          {actionLoading[user.chat_id] ? "..." : "Tolak"}
                        </button>
                      </div>
                    </div>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        )}

        {/* All Users Section */}
        <div>
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-2xl font-bold leading-tight text-gray-900">
              Semua User ({users.length})
            </h2>
            <button
              onClick={fetchUsers}
              className="inline-flex items-center px-4 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
            >
              🔄 Refresh
            </button>
          </div>

          <div className="bg-white shadow overflow-hidden sm:rounded-md">
            <ul className="divide-y divide-gray-200">
              {users.map((user) => (
                <li key={user.chat_id} className="px-6 py-4">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center">
                      <div className="flex-shrink-0 h-10 w-10">
                        <div className="h-10 w-10 rounded-full bg-gray-300 flex items-center justify-center">
                          <span className="text-sm font-medium text-gray-700">
                            {user.first_name ? user.first_name[0].toUpperCase() : '?'}
                          </span>
                        </div>
                      </div>
                      <div className="ml-4">
                        <div className="flex items-center">
                          <div className="text-sm font-medium text-gray-900">
                            {user.first_name} {user.last_name}
                          </div>
                          {user.username && (
                            <div className="ml-2 text-sm text-gray-500">
                              @{user.username}
                            </div>
                          )}
                        </div>
                        <div className="text-sm text-gray-500">
                          Chat ID: {user.chat_id} • Daftar: {formatDate(user.registered_at)}
                          {user.approved_at && (
                            <span> • Disetujui: {formatDate(user.approved_at)}</span>
                          )}
                        </div>
                      </div>
                    </div>
                    <div className="flex items-center space-x-3">
                      {getStatusBadge(user.status)}
                      {user.status === "approved" && (
                        <button
                          onClick={() => handleUserAction(user.chat_id, "block")}
                          disabled={actionLoading[user.chat_id]}
                          className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded text-white bg-gray-600 hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-500 disabled:opacity-50"
                        >
                          {actionLoading[user.chat_id] ? "..." : "Block"}
                        </button>
                      )}
                      {user.status === "rejected" && (
                        <button
                          onClick={() => handleUserAction(user.chat_id, "approve")}
                          disabled={actionLoading[user.chat_id]}
                          className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 disabled:opacity-50"
                        >
                          {actionLoading[user.chat_id] ? "..." : "Setujui"}
                        </button>
                      )}
                      {user.status === "blocked" && (
                        <button
                          onClick={() => handleUserAction(user.chat_id, "approve")}
                          disabled={actionLoading[user.chat_id]}
                          className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 disabled:opacity-50"
                        >
                          {actionLoading[user.chat_id] ? "..." : "Unblock"}
                        </button>
                      )}
                    </div>
                  </div>
                </li>
              ))}
            </ul>
          </div>

          {users.length === 0 && (
            <div className="text-center py-12">
              <span className="text-gray-500 text-lg">👥</span>
              <h3 className="mt-2 text-sm font-medium text-gray-900">Belum ada user</h3>
              <p className="mt-1 text-sm text-gray-500">
                User akan muncul setelah menggunakan command /start di bot Telegram.
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default UserManagement;