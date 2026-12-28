import numpy as np

from OpenGL.GL import *

from OpenGL.GL.shaders import compileProgram, compileShader

from graphics.shaders import (
    VERTEX_SHADER,
    FRAGMENT_SHADER
)


class Renderer:

    def __init__(self):

        self.shader = None

        # GPU resources indexed by object identity
        self.gpu_meshes = {}

        self.mvp_location = None
        self.color_location = None

    def initialize(self):

        # Compile and link shaders
        self.shader = compileProgram(

            compileShader(
                VERTEX_SHADER,
                GL_VERTEX_SHADER
            ),

            compileShader(
                FRAGMENT_SHADER,
                GL_FRAGMENT_SHADER
            )
        )

        # Retrieve shader uniform locations
        self.mvp_location = glGetUniformLocation(
            self.shader,
            "u_mvp"
        )

        self.color_location = glGetUniformLocation(
            self.shader,
            "u_color"
        )

        glEnable(GL_DEPTH_TEST)
        glEnable(GL_PROGRAM_POINT_SIZE)

    def create_gpu_mesh(self, obj):

        geometry = obj.geometry

        vertices = np.ascontiguousarray(
            geometry.vertices,
            dtype=np.float32
        )

        indices = np.ascontiguousarray(
            geometry.edges.flatten(),
            dtype=np.uint32
        )

        # Generate GPU objects
        vao = glGenVertexArrays(1)
        vbo = glGenBuffers(1)
        ebo = glGenBuffers(1)

        glBindVertexArray(vao)

        # Upload vertex data
        glBindBuffer(GL_ARRAY_BUFFER, vbo)

        glBufferData(
            GL_ARRAY_BUFFER,
            vertices.nbytes,
            vertices,
            GL_STATIC_DRAW
        )

        # Upload edge indices
        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, ebo)

        glBufferData(
            GL_ELEMENT_ARRAY_BUFFER,
            indices.nbytes,
            indices,
            GL_STATIC_DRAW
        )

        # Configure vertex attributes
        glVertexAttribPointer(
            0,
            3,
            GL_FLOAT,
            GL_FALSE,
            3 * 4,
            None
        )

        glEnableVertexAttribArray(0)

        glBindVertexArray(0)

        return {
            "vao": vao,
            "vbo": vbo,
            "ebo": ebo,
            "vertex_count": len(vertices),
            "edge_count": len(indices)
        }

    @staticmethod
    def perspective(fov, aspect, near, far):

        f = 1.0 / np.tan(np.radians(fov) / 2.0)

        matrix = np.zeros((4, 4), dtype=np.float32)

        matrix[0, 0] = f / aspect
        matrix[1, 1] = f

        matrix[2, 2] = (far + near) / (near - far)
        matrix[2, 3] = (2.0 * far * near) / (near - far)

        matrix[3, 2] = -1.0

        return matrix

    @staticmethod
    def view_matrix():

        matrix = np.identity(4, dtype=np.float32)

        matrix[2, 3] = -5.0

        return matrix

    def render(self, scene, width, height):

        if height <= 0 or width <= 0:
            return

        glViewport(0, 0, width, height)

        glClearColor(0.08, 0.09, 0.12, 1.0)

        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )

        glUseProgram(self.shader)

        projection = self.perspective(
            45.0,
            width / height,
            0.1,
            100.0
        )

        view = self.view_matrix()

        model = np.identity(4, dtype=np.float32)

        mvp = projection @ view @ model

        glUniformMatrix4fv(
            self.mvp_location,
            1,
            GL_TRUE,
            mvp
        )

        # Render all visible objects
        for obj in scene.get_visible_objects():

            object_id = id(obj)

            # Upload geometry only once
            if object_id not in self.gpu_meshes:

                self.gpu_meshes[object_id] = (
                    self.create_gpu_mesh(obj)
                )

            mesh = self.gpu_meshes[object_id]

            glBindVertexArray(mesh["vao"])

            glUniform3fv(
                self.color_location,
                1,
                obj.color
            )

            # Draw connecting lines
            glLineWidth(2.0)

            glDrawElements(
                GL_LINES,
                mesh["edge_count"],
                GL_UNSIGNED_INT,
                None
            )

            # Draw vertices
            glDrawArrays(
                GL_POINTS,
                0,
                mesh["vertex_count"]
            )

        glBindVertexArray(0)

        glUseProgram(0)