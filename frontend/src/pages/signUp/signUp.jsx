import { z } from "zod";
import { useForm } from "react-hook-form";
import { useState } from "react";

export const SignUp = () => {
  const [s, setS] = useState("");
  const { register } = useForm;

  const onSubmitHandler = async () => {};

  return (
    <form onSubmit={onSubmitHandler}>
      <input type="text" onChange={(e) => setS(e.target.value)} />
    </form>
  );
};
