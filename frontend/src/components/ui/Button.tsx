import * as React from "react";
import { cn } from "../../lib/utils";

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "default" | "ghost" | "gradient" | "secondary";
  size?: "sm" | "md" | "lg";
}

const variantClasses: Record<string, string> = {
  primary: "bg-blue-600 text-white hover:bg-blue-700",
  gradient:
    "bg-gradient-to-r from-indigo-500 to-blue-500 text-white hover:opacity-90",
  secondary: "bg-white text-gray-900 hover:bg-gray-50 border",
  default: "bg-gray-100 text-gray-900 hover:bg-gray-200",
  ghost: "bg-transparent text-gray-900 hover:bg-gray-100",
};

const sizeClasses: Record<string, string> = {
  sm: "px-3 py-1.5 text-sm",
  md: "px-4 py-2 text-base",
  lg: "px-6 py-3 text-lg",
};

export function Button({
  className,
  variant = "primary",
  size = "md",
  children,
  ...props
}: ButtonProps) {
  return (
    <button
      className={cn(
        "inline-flex items-center justify-center rounded-md font-medium transition-all duration-150",
        variantClasses[variant] || variantClasses["primary"],
        sizeClasses[size] || sizeClasses["md"],
        className
      )}
      {...props}
    >
      {children}
    </button>
  );
}

export default Button;
// End of Button component
