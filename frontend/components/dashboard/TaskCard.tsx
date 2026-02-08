'use client';

import Link from 'next/link';
import { Badge } from '@/components/ui/badge';
import { Checkbox } from '@/components/ui/checkbox';
import { Button } from '@/components/ui/button';
import { Calendar, Clock, Flag, Edit3Icon } from 'lucide-react';
import { cn } from '@/lib/utils';
import { apiClient } from '@/lib/api';
import { useState } from 'react';
import EditTaskModal from '@/components/dashboard/EditTaskModal';

interface TaskCardProps {
  task: {
    id: number; // Backend uses integer IDs
    title: string;
    description: string;
    completed: boolean;
    user_id: string;
    created_at: string;
    updated_at: string;
    priority?: 'low' | 'medium' | 'high';
    dueDate?: string;
  };
  onUpdate?: (updatedTask: any) => void; // Callback to update parent state
}

export default function TaskCard({ task, onUpdate }: TaskCardProps) {
  const priorityColors = {
    low: 'bg-green-100 text-green-800',
    medium: 'bg-yellow-100 text-yellow-800',
    high: 'bg-red-100 text-yellow-800',
  };

  const [isChecked, setIsChecked] = useState(task.completed);
  const [showEditModal, setShowEditModal] = useState(false);

  const handleToggleCompletion = async () => {
    try {
      // Update the completion status via the API
      const currentUser = apiClient.getCurrentUser();
      if (!currentUser) {
        console.error('User not authenticated');
        return;
      }

      // Toggle the completion status via the backend API
      const updatedTask = await apiClient.patch(
        `/${currentUser}/tasks/${task.id}/complete`
      );

      if (updatedTask) {
        // Update the local state with the response from the server
        setIsChecked(updatedTask.completed);

        // If onUpdate callback is provided, call it with the updated task
        if (onUpdate) {
          onUpdate(updatedTask);
        }
      } else {
        console.error('Failed to update task completion status');
      }
    } catch (error) {
      console.error('Error toggling task completion:', error);
    }
  };

  const handleEditSave = (updatedTask: any) => {
    // Close the modal and optionally update the parent state
    setShowEditModal(false);
    if (onUpdate) {
      onUpdate(updatedTask);
    }
  };

  return (
    <div className={cn(
      'flex items-start p-4 bg-white rounded-lg shadow-sm border',
      isChecked ? 'opacity-70' : ''
    )}>
      <Checkbox
        checked={isChecked}
        className="mt-0.5"
        onCheckedChange={(checked) => {
          setIsChecked(!!checked);
          handleToggleCompletion();
        }}
      />
      <div className="ml-3 flex-1 min-w-0">
        <div className="flex items-center justify-between">
          <h3 className={cn(
            'font-medium truncate',
            isChecked ? 'line-through text-slate-500' : 'text-slate-900'
          )}>
            {task.title}
          </h3>
          <Badge className={`${priorityColors[task.priority || 'medium']} ml-2`} variant="secondary">
            {task.priority || 'medium'}
          </Badge>
        </div>
        <p className="text-sm text-slate-600 mt-1 line-clamp-2">{task.description || 'No description'}</p>
        <div className="flex items-center mt-2 text-xs text-slate-500">
          {task.dueDate && (
            <>
              <Calendar className="h-3 w-3 mr-1" />
              <span>Due {task.dueDate}</span>
            </>
          )}
          <span className="mx-2">•</span>
          <span>Created {task.created_at?.substring(0, 10)}</span>
        </div>
      </div>
      <div className="ml-4 flex space-x-2">
        <Link href={`/tasks/${task.id}`}>
          <button
            type="button"
            className="inline-flex items-center rounded-md border border-gray-300 bg-white px-3 py-1.5 text-sm font-medium text-gray-700 shadow-sm hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-indigo-500"
          >
            View
          </button>
        </Link>
        <button
          type="button"
          className="inline-flex items-center rounded-md border border-gray-300 bg-white px-3 py-1.5 text-sm font-medium text-gray-700 shadow-sm hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-indigo-500"
          onClick={() => setShowEditModal(true)}
        >
          <Edit3Icon className="h-4 w-4 mr-1" />
          Edit
        </button>
        <button
          type="button"
          className="inline-flex items-center rounded-md border border-gray-300 bg-white px-3 py-1.5 text-sm font-medium text-gray-700 shadow-sm hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-indigo-500"
          onClick={async (e) => {
            e.preventDefault();
            if (window.confirm('Are you sure you want to delete this task?')) {
              try {
                const currentUser = apiClient.getCurrentUser();
                if (!currentUser) {
                  console.error('User not authenticated');
                  return;
                }

                await apiClient.delete(`/${currentUser}/tasks/${task.id}`);
                // Remove the task from the DOM by triggering a page refresh or updating parent state
                window.location.reload();
              } catch (error) {
                console.error('Error deleting task:', error);
                alert('Failed to delete task. Please try again.');
              }
            }
          }}
        >
          Delete
        </button>
      </div>

      {/* Edit Task Modal */}
      <EditTaskModal
        task={task}
        isOpen={showEditModal}
        onClose={() => setShowEditModal(false)}
        onSave={handleEditSave}
      />
    </div>
  );
}