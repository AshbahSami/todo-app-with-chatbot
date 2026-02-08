'use client';

import { useEffect, useState } from 'react';
import { notFound } from 'next/navigation';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Calendar, Clock, Flag, Edit3, Save, X } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { Checkbox } from '@/components/ui/checkbox';
import { apiClient } from '@/lib/api';

interface Task {
  id: number;
  title: string;
  description: string;
  completed: boolean;
  user_id: string;
  created_at: string;
  updated_at: string;
}

interface TaskFormData {
  title: string;
  description: string;
  completed: boolean;
}

interface TaskDetailPageProps {
  params: Promise<{ id: string }>;
}

export default function TaskDetailPage({ params }: TaskDetailPageProps) {
  const [task, setTask] = useState<Task | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [isEditing, setIsEditing] = useState(false);
  const [taskId, setTaskId] = useState<number | null>(null);
  const [formData, setFormData] = useState<TaskFormData>({ title: '', description: '', completed: false });
  const [saveLoading, setSaveLoading] = useState(false);

  useEffect(() => {
    // Resolve the params promise
    params.then(resolvedParams => {
      const id = parseInt(resolvedParams.id);
      setTaskId(id);

      const fetchTask = async () => {
        try {
          const currentUser = apiClient.getCurrentUser();
          if (!currentUser) {
            setError('User not authenticated');
            setLoading(false);
            return;
          }

          const fetchedTask = await apiClient.get<Task>(`/${currentUser}/tasks/${id}`);
          setTask(fetchedTask);
          setFormData({
            title: fetchedTask.title,
            description: fetchedTask.description || '',
            completed: fetchedTask.completed
          });
        } catch (err) {
          console.error('Failed to fetch task:', err);
          setError('Failed to load task');
        } finally {
          setLoading(false);
        }
      };

      fetchTask();
    }).catch(err => {
      console.error('Error resolving params:', err);
      setError('Invalid task ID');
      setLoading(false);
    });
  }, [params]);

  if (loading) {
    return (
      <div className="space-y-6">
        <div className="animate-pulse">
          <div className="h-8 bg-slate-200 rounded w-3/4 mb-4"></div>
          <div className="h-4 bg-slate-200 rounded w-1/4 mb-6"></div>
        </div>
        <Card>
          <CardHeader>
            <CardTitle className="h-6 bg-slate-200 rounded w-1/3"></CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div className="h-4 bg-slate-200 rounded w-full"></div>
              <div className="h-4 bg-slate-200 rounded w-5/6"></div>
              <div className="h-4 bg-slate-200 rounded w-4/6"></div>
            </div>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (error || !task) {
    return (
      <div className="text-center py-8">
        <div className="text-red-600 mb-4">{error || 'Task not found'}</div>
        <Button onClick={() => window.history.back()}>
          Go Back
        </Button>
      </div>
    );
  }

  const priorityColors = {
    low: 'bg-green-100 text-green-800',
    medium: 'bg-yellow-100 text-yellow-800',
    high: 'bg-red-100 text-red-800',
  };

  const handleEditClick = () => {
    setIsEditing(true);
  };

  const handleCancelEdit = () => {
    setIsEditing(false);
    setFormData({
      title: task.title,
      description: task.description || '',
      completed: task.completed
    });
  };

  const handleSaveEdit = async () => {
    if (!taskId) return;

    setSaveLoading(true);
    try {
      const currentUser = apiClient.getCurrentUser();
      if (!currentUser) {
        setError('User not authenticated');
        return;
      }

      const updatedTask = await apiClient.put<Task>(`/${currentUser}/tasks/${taskId}`, {
        title: formData.title,
        description: formData.description,
        completed: formData.completed
      });

      setTask(updatedTask);
      setIsEditing(false);

      // Show success feedback to user
      const toast = (await import('@/hooks/use-toast')).useToast();
      toast.toast({
        title: 'Success',
        description: 'Task updated successfully!',
      });
    } catch (err) {
      console.error('Failed to update task:', err);
      setError('Failed to update task');
    } finally {
      setSaveLoading(false);
    }
  };

  const handleFieldChange = (field: keyof TaskFormData, value: string | boolean) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-start">
        <div>
          {isEditing ? (
            <Input
              value={formData.title}
              onChange={(e) => handleFieldChange('title', e.target.value)}
              className="text-3xl font-bold text-slate-900 mb-2"
            />
          ) : (
            <h1 className="text-3xl font-bold text-slate-900">{task.title}</h1>
          )}
          <div className="flex items-center mt-2 space-x-2">
            <Badge className={priorityColors['medium']} variant="secondary">
              medium
            </Badge>
            <Badge variant={task.completed ? "default" : "outline"}>
              {task.completed ? 'Completed' : 'Pending'}
            </Badge>
            {isEditing && (
              <div className="flex items-center ml-2">
                <span className="mr-2">Completed:</span>
                <Checkbox
                  checked={formData.completed}
                  onCheckedChange={(checked) => handleFieldChange('completed', !!checked)}
                />
              </div>
            )}
          </div>
        </div>

        <div className="flex space-x-2">
          {isEditing ? (
            <>
              <Button onClick={handleSaveEdit} disabled={saveLoading}>
                <Save className="h-4 w-4 mr-2" />
                {saveLoading ? 'Saving...' : 'Save'}
              </Button>
              <Button variant="outline" onClick={handleCancelEdit}>
                <X className="h-4 w-4 mr-2" />
                Cancel
              </Button>
            </>
          ) : (
            <Button onClick={handleEditClick}>
              <Edit3 className="h-4 w-4 mr-2" />
              Edit Task
            </Button>
          )}
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Details</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div>
            <h3 className="text-sm font-medium text-slate-500">Description</h3>
            {isEditing ? (
              <Textarea
                value={formData.description}
                onChange={(e) => handleFieldChange('description', e.target.value)}
                className="mt-1"
              />
            ) : (
              <p className="mt-1 text-slate-900 whitespace-pre-wrap">{task.description || 'No description'}</p>
            )}
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <h3 className="text-sm font-medium text-slate-500">Created At</h3>
              <div className="flex items-center mt-1 text-slate-900">
                <Calendar className="h-4 w-4 mr-2" />
                <span>{task.created_at?.substring(0, 10)}</span>
              </div>
            </div>

            <div>
              <h3 className="text-sm font-medium text-slate-500">Updated At</h3>
              <div className="flex items-center mt-1 text-slate-900">
                <Clock className="h-4 w-4 mr-2" />
                <span>{task.updated_at?.substring(0, 10)}</span>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}