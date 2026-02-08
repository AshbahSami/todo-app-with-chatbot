import { cn } from "@/lib/utils";
import { format } from "date-fns";

interface MessageBubbleProps {
  content: string;
  role: "user" | "assistant";
  timestamp: Date;
  isLoading?: boolean;
}

export const MessageBubble = ({
  content,
  role,
  timestamp,
  isLoading = false
}: MessageBubbleProps) => {
  return (
    <div className={cn(
      "flex w-full",
      role === "user" ? "justify-end" : "justify-start"
    )}>
      <div className={cn(
        "max-w-xs lg:max-w-md px-4 py-2 rounded-lg shadow-sm",
        role === "user"
          ? "bg-blue-500 text-white rounded-br-none"
          : "bg-gray-100 text-gray-800 rounded-bl-none"
      )}>
        <div className="whitespace-pre-wrap break-words">
          {isLoading ? (
            <div className="flex items-center">
              <span>Thinking</span>
              <span className="ml-1 animate-pulse">.</span>
              <span className="animate-pulse">.</span>
              <span className="animate-pulse">.</span>
            </div>
          ) : (
            content
          )}
        </div>
        <div className={cn(
          "text-xs mt-1 opacity-70",
          role === "user" ? "text-blue-100" : "text-gray-500"
        )}>
          {format(timestamp, "HH:mm")}
        </div>
      </div>
    </div>
  );
};