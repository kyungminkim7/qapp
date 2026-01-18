from conan import ConanFile
from conan.tools.cmake import CMakeToolchain, CMake, cmake_layout, CMakeDeps


class qappRecipe(ConanFile):
    name = "qapp"
    version = "0.0.1"
    package_type = "application"

    settings = "os", "compiler", "build_type", "arch"

    exports_sources = "CMakeLists.txt", "src/*"

    default_options = {
        "qt/*:shared": True,
        "qt/*:openssl": False,
        "qt/*:qtwayland": True,
        "qt/*:with_egl": True,
        "qt/*:with_pq": False,
        "qt/*:with_x11": False,
    }

    def layout(self):
        cmake_layout(self)

    def build_requirements(self):
        self.tool_requires("cmake/[>=3.15]")

    def requirements(self):
        self.requires("qt/6.10.1")

    def generate(self):
        deps = CMakeDeps(self)
        deps.generate()
        tc = CMakeToolchain(self)
        tc.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
