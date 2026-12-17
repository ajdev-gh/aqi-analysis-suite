{
  description = "AQI Analysis Suite - Python 3.14 desktop analytics app with Nix flakes";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.11";
    flake-parts.url = "github:hercules-ci/flake-parts";
  };

  outputs = inputs@{ flake-parts, ... }:
    flake-parts.lib.mkFlake { inherit inputs; } {
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];

      perSystem = { pkgs, ... }:
        let
          pyPkgs = pkgs.python314Packages;
          pythonEnv = pkgs.python314.withPackages (ps: with ps; [
            numpy
            pandas
            matplotlib
            seaborn
            requests
            pytest
            tkinter
          ]);
          appPkg = pyPkgs.buildPythonApplication {
            pname = "aqi-analysis-suite";
            version = "0.1.0";
            pyproject = true;
            src = ./.;

            build-system = with pyPkgs; [
              setuptools
            ];

            dependencies = with pyPkgs; [
              numpy
              pandas
              matplotlib
              seaborn
              requests
              tkinter
            ];

            nativeCheckInputs = with pyPkgs; [
              pytest
            ];

            doCheck = true;
            checkPhase = ''
              runHook preCheck
              pytest -v
              runHook postCheck
            '';

            meta = {
              description = "Cross-platform AQI Data Analysis desktop application";
              mainProgram = "aqi-analysis-suite";
            };
          };
        in
        {
          packages = {
            default = appPkg;
            aqi-analysis-suite = appPkg;
          };

          apps.default = {
            type = "app";
            program = "${appPkg}/bin/aqi-analysis-suite";
          };

          devShells.default = pkgs.mkShell {
            packages = [
              pythonEnv
            ];
          };
        };
    };
}
