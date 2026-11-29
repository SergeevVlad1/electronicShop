export const ACCESS_TOKEN_KEY = "access_token";

export const tokenStorage = {
  getAccessToken: (): string | null => localStorage.getItem(ACCESS_TOKEN_KEY),
  setAccessToken: (accessToken: string) => localStorage.setItem(ACCESS_TOKEN_KEY, accessToken),
  deleteAccessToken: () => localStorage.removeItem(ACCESS_TOKEN_KEY),
};