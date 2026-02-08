'use client';

import { Suspense, useState } from 'react';
import TaskList from '@/components/dashboard/TaskList';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { apiClient } from '@/lib/api';
import { ChatInterface } from '@/components/chat/ChatInterface';

interface TaskFormData {
  title: string;
  description: string;
}

export default function DashboardPage() {
  const [isOpen, setIsOpen] = useState(false);
  const [formData, setFormData] = useState<TaskFormData>({ title: '', description: '' });
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);

    try {
      const currentUser = apiClient.getCurrentUser();
      if (!currentUser) {
        alert('User not authenticated');
        return;
      }

      // Create the new task via the backend API
      const response = await apiClient.post(`/${currentUser}/tasks`, {
        title: formData.title,
        description: formData.description
      });

      if (response) {
        alert('Task created successfully!');

        // Reset form and close dialog
        setFormData({ title: '', description: '' });
        setIsOpen(false);
      }
    } catch (error) {
      console.error('Failed to create task:', error);
      alert('Failed to create task. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-slate-900">Dashboard</h1>
        <Dialog open={isOpen} onOpenChange={setIsOpen}>
          <DialogTrigger asChild>
            <Button className="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 transition-colors">
              New Task
            </Button>
          </DialogTrigger>
          <DialogContent>
            <DialogHeader>
              <DialogTitle>Create New Task</DialogTitle>
            </DialogHeader>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label htmlFor="title" className="block text-sm font-medium text-slate-700 mb-1">
                  Title *
                </label>
                <Input
                  id="title"
                  value={formData.title}
                  onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                  required
                  placeholder="Task title"
                  minLength={1}
                  maxLength={200}
                />
              </div>
              <div>
                <label htmlFor="description" className="block text-sm font-medium text-slate-700 mb-1">
                  Description
                </label>
                <Textarea
                  id="description"
                  value={formData.description}
                  onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                  placeholder="Task description"
                  maxLength={1000}
                />
              </div>
              <div className="flex justify-end space-x-2 pt-4">
                <Button
                  type="button"
                  variant="outline"
                  onClick={() => setIsOpen(false)}
                >
                  Cancel
                </Button>
                <Button
                  type="submit"
                  disabled={isLoading || !formData.title.trim()}
                >
                  {isLoading ? 'Creating...' : 'Create Task'}
                </Button>
              </div>
            </form>
          </DialogContent>
        </Dialog>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Left column - Task list */}
        <div className="lg:col-span-1">
          <h2 className="text-xl font-semibold mb-4">Your Tasks</h2>
          <Suspense>
            <TaskList />
          </Suspense>
        </div>

        {/* Right column - AI Chat Assistant */}
        <div className="lg:col-span-1">
          <h2 className="text-xl font-semibold mb-4">AI Task Assistant</h2>
          <ChatInterface />
        </div>
      </div>
    </div>
  );
}