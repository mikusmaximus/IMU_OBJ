from pathlib import Path

from graphics.geometry import Geometry


class OBJLoader:

    @staticmethod
    def load(filepath):

        filepath = Path(filepath)

        if not filepath.is_file():
            raise FileNotFoundError(
                f"OBJ file not found: {filepath}"
            )

        vertices = []
        edges = []

        with filepath.open("r", encoding="utf-8") as file:

            for line_number, line in enumerate(file, start=1):

                line = line.strip()

                # Ignore blank lines and comments
                if not line or line.startswith("#"):
                    continue

                parts = line.split()

                command = parts[0]

                try:

                    if command == "v":

                        if len(parts) < 4:
                            raise ValueError(
                                "Vertex requires three coordinates"
                            )

                        vertex = [
                            float(parts[1]),
                            float(parts[2]),
                            float(parts[3])
                        ]

                        vertices.append(vertex)

                    elif command == "l":

                        if len(parts) < 3:
                            raise ValueError(
                                "Line requires at least two vertices"
                            )

                        indices = []

                        for reference in parts[1:]:

                            # Ignore optional texture/normal references
                            index_text = reference.split("/")[0]

                            if not index_text:
                                raise ValueError(
                                    "Missing vertex index"
                                )

                            index = int(index_text)

                            # OBJ indices start at 1.
                            # Negative indices are relative to
                            # the vertices defined so far.
                            if index > 0:
                                index = index - 1

                            elif index < 0:
                                index = len(vertices) + index

                            else:
                                raise ValueError(
                                    "OBJ vertex index cannot be zero"
                                )

                            if index < 0 or index >= len(vertices):
                                raise ValueError(
                                    "Line references an invalid vertex"
                                )

                            indices.append(index)

                        # Convert polyline into individual edges
                        for i in range(len(indices) - 1):

                            edges.append([
                                indices[i],
                                indices[i + 1]
                            ])

                    elif command == "f":

                        raise ValueError(
                            "Face definitions are not supported"
                        )

                except ValueError as error:

                    raise ValueError(
                        f"OBJ parsing error at line "
                        f"{line_number}: {error}"
                    ) from error

        return Geometry(vertices, edges)