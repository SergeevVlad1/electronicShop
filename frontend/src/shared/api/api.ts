import axios from "axios";

export const requestHandler = async ({ header }: { header?: any }) => {
  const contentType = header || { "Content-Type": "application/json" };
  
  try {
    const instance = axios.create({
      baseURL: import.meta.env.VITE_API_URL,
      headers: contentType,
    });

    instance.interceptors.request.use((config) => {
      return config;
    });

    return instance;
  } catch (e) {
    throw new Error(e as string);
  }
};