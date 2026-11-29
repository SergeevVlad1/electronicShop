import { z } from "zod";
import { useForm } from "react-hook-form";

export const SignUp = () => {
const passwordSchema = z
    .string()
    .min(8, "Пароль должен содержать минимум 8 символов")
    .max(64, "Пароль не должен превышать 64 символа")
    .regex(/[A-Z]/, "Добавьте хотя бы одну заглавную букву")
    .regex(/[a-z]/, "Добавьте хотя бы одну строчную букву")
    .regex(/[0-9]/, "Добавьте хотя бы одну цифру")
    .regex(/[^A-Za-z0-9]/, "Добавьте хотя бы один спецсимвол");

  const chema = z.object({
    firstname: z
      .string()
      .min(2, "Мигимум 2 символа")
      .max(50, "Максимум 50 символов")
      .regex(/^[А-Яа-яA-Za-z]+$/, "Только буквы"),
    email: z
      .string()
      .email("Неверный формат email")
      .min(2, "Мигимум 2 символа")
      .max(50, "Максимум 50 символов"),
    password: passwordSchema,
  });


  const { register } = useForm;

  const onSubmitHandler = async () => {};

  return (
    <form onSubmit={onSubmitHandler}>
      <input type="text" onChange={(e) => setS(e.target.value)} />
    </form>
  );
};
