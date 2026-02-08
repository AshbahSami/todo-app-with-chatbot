import { Button } from '@/components/ui/button';
import { PlusCircle } from 'lucide-react';
import Link from 'next/link';

interface EmptyStateProps {
  message?: string;
}

export default function EmptyState({ message = "You don't have any tasks yet." }: EmptyStateProps) {
  return (
    <div className="text-center py-12">
      <div className="mx-auto h-24 w-24 flex items-center justify-center rounded-full bg-slate-100">
        <PlusCircle className="h-12 w-12 text-slate-400" />
      </div>
      <h3 className="mt-4 text-lg font-medium text-slate-900">No tasks</h3>
      <p className="mt-2 text-slate-500">
        {message}
      </p>
      <div className="mt-6">
        <Link href="/tasks">
          <Button>
            <PlusCircle className="h-4 w-4 mr-2" />
            New Task
          </Button>
        </Link>
      </div>
    </div>
  );
}