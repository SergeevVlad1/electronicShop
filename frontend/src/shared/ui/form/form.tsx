import { useForm } from "react-hook-form";
import z from "zod";
import { zodResolver } from "@hookform/resolvers/zod";

interface ISchema {
  name: string;
}

enum EFieldType {
  INPUT = "input",
  TEXTAREA = "textarea",
  SELECT = "select",
  CHECKBOX = "checkbox",
  RADIO = "radio",
}

interface IFields {
  name: string;
  type: EFieldType;
  label: string;
}

interface IForm {
  fields: IFields[];
  schema: any;
}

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
});

export const Form = ({ fields, schema }: IForm) => {
  const {
    register,
    formState: { errors },
    getErrors,
    handleSubmit,
  } = useForm({
    resolver: zodResolver(schema),
  });

  const onSubmitHandler = (data) => {
    console.log(data);
  };

  return (
    <form onSubmit={handleSubmit(onSubmitHandler)} action="">
      {fields.map((field) => field.name)}
    </form>
  );
};
