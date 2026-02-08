import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Shield, Lock, CheckCircle } from "lucide-react";

export default function AuthLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-50 to-blue-50 p-4">
      <div className="absolute top-4 left-4 flex items-center space-x-2">
        <Lock className="h-6 w-6 text-indigo-600" />
        <span className="text-xl font-bold text-slate-800">TodoApp</span>
      </div>

      <Card className="w-full max-w-md shadow-lg border-0 sm:border">
        <CardHeader className="space-y-2 pb-4">
          <div className="flex justify-center">
            <div className="bg-indigo-100 p-3 rounded-full">
              <Shield className="h-8 w-8 text-indigo-600" />
            </div>
          </div>
          <CardTitle className="text-2xl text-center">Welcome Back</CardTitle>
          <CardDescription className="text-center">
            Secure and trustworthy task management
          </CardDescription>
        </CardHeader>
        <CardContent>
          {children}

          <div className="mt-6 flex items-center justify-center text-sm text-slate-500">
            <CheckCircle className="h-4 w-4 mr-1" />
            <span>Enterprise-grade security</span>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}