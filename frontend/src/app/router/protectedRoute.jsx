import { Outlet } from "react-router-dom";
import { tokenStorage } from "../../shared/tokenStorage/tokenStorage";

export const ProtectedRoute = () => {
  const getToken = tokenStorage.getAccessToken();
  return <>{getToken ? <Outlet /> : <div>Сначала авторизуйтесь</div>}</>;
};
