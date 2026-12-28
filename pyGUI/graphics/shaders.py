VERTEX_SHADER = """
#version 330 core

layout (location = 0) in vec3 a_position;

uniform mat4 u_mvp;

void main()
{
    gl_Position = u_mvp * vec4(a_position, 1.0);
    gl_PointSize = 6.0;
}
"""


FRAGMENT_SHADER = """
#version 330 core

uniform vec3 u_color;

out vec4 FragColor;

void main()
{
    FragColor = vec4(u_color, 1.0);
}
"""