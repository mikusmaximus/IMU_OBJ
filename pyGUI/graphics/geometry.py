import numpy as np


class Geometry:

    def __init__(self, vertices, edges):

        self.vertices = np.asarray(
            vertices,
            dtype=np.float32
        )

        self.edges = np.asarray(
            edges,
            dtype=np.uint32
        )

        self.validate()

    def validate(self):

        if self.vertices.ndim != 2 or self.vertices.shape[1] != 3:
            raise ValueError("Vertices must have shape (N, 3)")

        if self.edges.ndim != 2 or self.edges.shape[1] != 2:
            raise ValueError("Edges must have shape (N, 2)")

        if len(self.vertices) == 0:
            raise ValueError("Geometry must contain at least one vertex")

        if not np.all(np.isfinite(self.vertices)):
            raise ValueError("Vertices contain invalid coordinates")

        if len(self.edges) > 0:
            if np.any(self.edges >= len(self.vertices)):
                raise ValueError("Edge references an invalid vertex")

    def get_vertex_count(self):

        return len(self.vertices)

    def get_edge_count(self):

        return len(self.edges)