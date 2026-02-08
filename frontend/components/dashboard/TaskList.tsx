'use client';

import { useState, useEffect } from 'react';
import { apiClient } from '@/lib/api';
import TaskCard from '@/components/dashboard/TaskCard';
import EmptyState from '@/components/dashboard/EmptyState';

interface Task {
  id: number; // Backend uses integer IDs
  title: string;
  description: string;
  completed: boolean;
  user_id: string;
  created_at: string;
  updated_at: string;
  // Add priority field if needed, or map from other properties
  priority?: 'low' | 'medium' | 'high';
  dueDate?: string;
}

export default function TaskList() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState<'all' | 'active' | 'completed'>('all');
  const [sort, setSort] = useState<'created' | 'title'>('created');
  const [error, setError] = useState<string | null>(null);

  // Get current user ID from the API client
  const currentUser = apiClient.getCurrentUser();

  useEffect(() => {
    const fetchTasks = async () => {
      if (!currentUser) {
        setError('User not authenticated');
        setLoading(false);
        return;
      }

      try {
        // Fetch tasks from backend API - using the current user ID
        // Include filter and sort parameters
        let endpoint = `/${currentUser}/tasks`;
        const params = new URLSearchParams();

        // Map our filter to backend status filter
        if (filter === 'active') {
          params.append('status', 'pending');
        } else if (filter === 'completed') {
          params.append('status', 'completed');
        } else {
          params.append('status', 'all');
        }

        // Add sort parameter
        params.append('sort', sort);

        if (params.toString()) {
          endpoint += `?${params.toString()}`;
        }

        const response = await apiClient.get<Task[]>(endpoint);
        setTasks(response);
        setError(null);
      } catch (err) {
        console.error('Failed to fetch tasks:', err);
        setError('Failed to load tasks');
      } finally {
        setLoading(false);
      }
    };

    fetchTasks();
  }, [currentUser, filter, sort]);

  if (loading) {
    return (
      <div className="space-y-4">
        <div className="flex space-x-2 mb-4">
          <button className="px-3 py-1 rounded-md bg-indigo-100 text-indigo-800">All</button>
          <button className="px-3 py-1 rounded-md bg-slate-100 text-slate-800">Active</button>
          <button className="px-3 py-1 rounded-md bg-slate-100 text-slate-800">Completed</button>
        </div>
        <div className="space-y-3">
          {[...Array(3)].map((_, i) => (
            <div key={i} className="flex items-center space-x-4 p-4 bg-white rounded-lg shadow-sm">
              <div className="animate-pulse h-5 w-5 rounded-full bg-slate-200"></div>
              <div className="flex-1 space-y-2">
                <div className="animate-pulse h-4 bg-slate-200 rounded w-3/4"></div>
                <div className="animate-pulse h-3 bg-slate-200 rounded w-1/2"></div>
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-8">
        <div className="text-red-600 mb-4">{error}</div>
        <button
          className="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 transition-colors"
          onClick={() => window.location.reload()}
        >
          Retry
        </button>
      </div>
    );
  }

  // Show empty state if there are no tasks after backend filtering
  if (tasks.length === 0) {
    // Show a different empty state based on the current filter
    let emptyStateMessage = "You don't have any tasks yet.";
    if (filter === 'active') {
      emptyStateMessage = "You don't have any active tasks.";
    } else if (filter === 'completed') {
      emptyStateMessage = "You don't have any completed tasks yet.";
    }

    return <EmptyState message={emptyStateMessage} />;
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap gap-2 mb-4">
        <div className="flex space-x-1">
          <button
            className={`px-3 py-1 rounded-md ${
              filter === 'all' ? 'bg-indigo-100 text-indigo-800' : 'bg-slate-100 text-slate-800'
            }`}
            onClick={() => setFilter('all')}
          >
            All
          </button>
          <button
            className={`px-3 py-1 rounded-md ${
              filter === 'active' ? 'bg-indigo-100 text-indigo-800' : 'bg-slate-100 text-slate-800'
            }`}
            onClick={() => setFilter('active')}
          >
            Active
          </button>
          <button
            className={`px-3 py-1 rounded-md ${
              filter === 'completed' ? 'bg-indigo-100 text-indigo-800' : 'bg-slate-100 text-slate-800'
            }`}
            onClick={() => setFilter('completed')}
          >
            Completed
          </button>
        </div>

        <div className="flex space-x-1 ml-2">
          <button
            className={`px-3 py-1 rounded-md ${
              sort === 'created' ? 'bg-indigo-100 text-indigo-800' : 'bg-slate-100 text-slate-800'
            }`}
            onClick={() => setSort('created')}
          >
            Sort by Date
          </button>
          <button
            className={`px-3 py-1 rounded-md ${
              sort === 'title' ? 'bg-indigo-100 text-indigo-800' : 'bg-slate-100 text-slate-800'
            }`}
            onClick={() => setSort('title')}
          >
            Sort by Title
          </button>
        </div>
      </div>

      <div className="space-y-3">
        {tasks.map(task => (
          <TaskCard
            key={task.id}
            task={{
              ...task,
              id: task.id,
              title: task.title,
              description: task.description || '',
              completed: task.completed,
              user_id: task.user_id,
              created_at: task.created_at,
              updated_at: task.updated_at,
              priority: task.priority || 'medium',
              dueDate: task.dueDate || task.created_at?.substring(0, 10),
            }}
            onUpdate={(updatedTask) => {
              // Update the task in the local state
              setTasks(prevTasks =>
                prevTasks.map(t => t.id === updatedTask.id ? updatedTask : t)
              );
            }}
          />
        ))}
      </div>
    </div>
  );
}