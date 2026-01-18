cmake_minimum_required(VERSION 3.15)
project(qapp CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(Qt6 CONFIG REQUIRED COMPONENTS
    Core
    Gui
    Widgets
    GuiPrivate
)

qt_standard_project_setup()

qt_add_executable(qapp
    src/Main.cpp
    src/MainWindow.cpp
    src/MainWindow.ui
)

target_include_directories(qapp PRIVATE
    "${CMAKE_CURRENT_SOURCE_DIR}/include"
    "${CMAKE_CURRENT_SOURCE_DIR}/src"
)

# qt_add_resources(qapp image
#     PREFIX "/"
#     FILES
#         assets/image/awesomeface.png
#         assets/image/container.png
#         assets/image/container2.png
#         assets/image/container2_specular.png
# )

# qt_add_resources(qapp nanosuit
#     PREFIX "/"
#     FILES
#         assets/model/nanosuit/arm_dif.png
#         assets/model/nanosuit/arm_showroom_ddn.png
#         assets/model/nanosuit/arm_showroom_spec.png
#         assets/model/nanosuit/body_dif.png
#         assets/model/nanosuit/body_showroom_ddn.png
#         assets/model/nanosuit/body_showroom_spec.png
#         assets/model/nanosuit/glass_ddn.png
#         assets/model/nanosuit/glass_dif.png
#         assets/model/nanosuit/hand_dif.png
#         assets/model/nanosuit/hand_showroom_ddn.png
#         assets/model/nanosuit/hand_showroom_spec.png
#         assets/model/nanosuit/helmet_diff.png
#         assets/model/nanosuit/helmet_showroom_ddn.png
#         assets/model/nanosuit/helmet_showroom_spec.png
#         assets/model/nanosuit/leg_dif.png
#         assets/model/nanosuit/leg_showroom_ddn.png
#         assets/model/nanosuit/leg_showroom_spec.png
#         assets/model/nanosuit/LICENSE.txt
#         assets/model/nanosuit/nanosuit.mtl
#         assets/model/nanosuit/nanosuit.obj
# )

# qt_add_resources(qapp shader
#     PREFIX "/"
#     FILES
#         assets/shader/Light.frag
#         assets/shader/Light.vert
# )

# qt_add_resources(qapp skybox
#     PREFIX "/"
#     FILES
#         assets/skybox/TropicalSunnyDayBack2048.png
#         assets/skybox/TropicalSunnyDayDown2048.png
#         assets/skybox/TropicalSunnyDayFront2048.png
#         assets/skybox/TropicalSunnyDayLeft2048.png
#         assets/skybox/TropicalSunnyDayRight2048.png
#         assets/skybox/TropicalSunnyDayUp2048.png
#         assets/skybox/back.png
#         assets/skybox/bottom.png
#         assets/skybox/front.png
#         assets/skybox/left.png
#         assets/skybox/right.png
#         assets/skybox/top.png
# )

target_link_libraries(qapp PRIVATE
    Qt6::Core
    Qt6::Gui
    Qt6::Widgets
    Qt6::QXcbIntegrationPlugin
    Qt6::GuiPrivate
)
