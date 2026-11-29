import { useForm } from "react-hook-form";
import z from "zod";

interface IFields {
  name: string;
  type: string;
  label: string;
}

interface IForm {
  fields: IFields[];
  schema: z.ZodType<any>;
}

export const Form = ({ fields, schema }: IForm) => {
  const {
    register,
    formState: { errors },
    handleSubmit,
  } = useForm({
    resolver: (data) => {
      try {
        const result = schema.safeParse(data);
        return {
          values: result.success ? result.data : {},
          errors: result.success ? {} : result.error.issues.reduce((acc, issue) => {
            acc[issue.path[0]] = { message: issue.message };
            return acc;
          }, {} as any),
        };
      } catch (e) {
        return {
          values: {},
          errors: {},
        };
      }
    },
  });

  const onSubmitHandler = (data: any) => {
    console.log(data);
  };

  return (
    <form onSubmit={handleSubmit(onSubmitHandler)} action="">
      {fields.map((field) => (
        <div key={field.name}>
          <label>{field.label}</label>
          <input
            type={field.type}
            {...register(field.name)}
          />
          {errors[field.name] && (
            <span>{errors[field.name]?.message?.toString()}</span>
          )}
        </div>
      ))}
    </form>
  );
};
