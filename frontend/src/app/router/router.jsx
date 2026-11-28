import { createBrowserRouter } from "react-router-dom";
import { SignIn } from "../../pages/signIn/signIn";
import { SignUp } from "../../pages/signUp/signUp";
import { Layout } from "../layout/layout";
import { ShopPage } from "../../pages/shop/shop";
import { CartPage } from "../../pages/cart/cart";
import { ProtectedRoute } from "./protectedRoute";

export const router = createBrowserRouter([
  {
    path: "/",
    element: <Layout />,
    children: [
      {
        path: "/signIn",
        element: <SignIn />,
      },
      {
        path: "/signup",
        element: <SignUp />,
      },
      {
        element: <ProtectedRoute />,
        children: [
          {
            path: "/shop",
            element: <ShopPage />,
          },
          {
            path: "/cart",
            element: <CartPage />,
          },
        ],
      },
    ],
  },
]);
