from typing_extensions import override

from comfy_api.latest import ComfyExtension, io


class AnySwitchImage(io.ComfyNode):
    @classmethod
    def define_schema(cls):
        images = io.Autogrow.TemplateNames(
            input=io.Image.Input("image", optional=True),
            names=[f"image_{index:02d}" for index in range(1, 101)],
            min=1,
        )
        return io.Schema(
            node_id="AnySwitchImage",
            display_name="Any Switch Image",
            category="image",
            description="Outputs the first available image, checking connected inputs from top to bottom.",
            inputs=[io.Autogrow.Input("images", template=images)],
            outputs=[io.Image.Output(display_name="image")],
        )

    @classmethod
    def execute(cls, images: io.Autogrow.Type) -> io.NodeOutput:
        image = next((image for image in images.values() if image is not None), None)
        return io.NodeOutput(image)


class AnySwitchImageExtension(ComfyExtension):
    @override
    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [AnySwitchImage]


async def comfy_entrypoint() -> AnySwitchImageExtension:
    return AnySwitchImageExtension()


__all__ = ["comfy_entrypoint"]
