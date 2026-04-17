from os.path import join
from pathlib import Path

from conan import ConanFile
from conan.tools.cmake import CMake, CMakeDeps, cmake_layout
from conan.tools.files import copy

class DebugExampleConan(ConanFile):
    name = "debug_example"
    package_type = "application"
    license = "GNU General Public License v3.0"
    author = "anicca"
    description = "A debug example for ILAS"
    settings = "os", "compiler", "build_type", "arch"
    options = {"coverage": [True, False]}
    default_options = {"coverage": False}
    generators = {"CMakeToolchain"}
    exports_sources = {
        "*.c"
    }

    def requirements(self):
        pass

    def generate(self):
        deps = CMakeDeps(self)
        deps.check_components_exist = True
        deps.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        copy(self, "debug_example", dst=join(self.package_folder, "bin"), src=self.build_folder)
        
    def deploy(self):
        copy(self, "*", self.package_folder, self.deploy_folder)

    def layout(self):
        build_folder = join("build", str(self.settings.arch))
        if self.options.coverage:
            build_folder = join("build", "coverage", str(self.settings.arch))
        cmake_layout(self, build_folder=build_folder)

    def package_info(self):
        self.cpp_info.libs = ["debug_example"]