import axios from "axios";

export const requestHandler = async ({ header }) => {
  const contentType = header || { "Content-Type": "application/json" };
  
  try {
    const response = await axios.create({
      baseURL: import.meta.env.VITE_API_URL,
      headers: contentType,
    });


    response.interceptors.request.use({
      
    })
  } catch (e) {
    throw new Error(e);
  }
};
