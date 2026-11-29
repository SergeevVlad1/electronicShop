import { useToastStore } from "../../shared/store/toast/toast";
import { Outlet } from "react-router-dom";

export const Layout = () => {
  const { addToast, toasts } = useToastStore();

  console.log(toasts);
  return (
    <>
      <Outlet />
    </>
  );
};
