import { Form } from "../../shared/ui/form/form"
import { z } from "zod"

export const SignInForm = () => {
    return <Form fields={[]} schema={z.object({})} />
}