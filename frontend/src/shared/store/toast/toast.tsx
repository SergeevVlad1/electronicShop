import { create } from "zustand";

interface ToastItem {
  id: number;
  name?: string;
  message?: string;
}

interface ToastState {
  toasts: ToastItem[];
  addToast: (toast: ToastItem) => void;
  deleteToast: (toast: ToastItem) => void;
}

export const useToastStore = create<ToastState>((set) => ({
  toasts: [],

  addToast: (toast) => {
    set((state) => ({
      toasts: [
        ...state.toasts,
        { id: toast.id, name: toast.name, message: toast.message },
      ],
    }));
  },
  deleteToast: (toast) => {
    set((state) => ({
      toasts: [...state.toasts.filter((item) => item.id !== toast.id)],
    }));
  },
}));
