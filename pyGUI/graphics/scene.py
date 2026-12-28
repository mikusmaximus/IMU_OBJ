class Scene:

    def __init__(self):

        self.objects = {}

    def add_object(self, object3d):

        if object3d.name in self.objects:
            raise ValueError(
                f"Object '{object3d.name}' already exists"
            )

        self.objects[object3d.name] = object3d

    def remove_object(self, object_name):

        if object_name in self.objects:
            del self.objects[object_name]

    def get_object(self, object_name):

        return self.objects.get(object_name)

    def get_visible_objects(self):

        return [
            obj for obj in self.objects.values()
            if obj.visible
        ]

    def clear_scene(self):

        self.objects.clear()