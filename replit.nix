{ pkgs }: {
  deps = [
    pkgs.python311Full
    pkgs.replitPackages.prybar-python311
    pkgs.replitPackages.stderred
  ];
  env = {
    PYTHON_LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
      # Add any libraries needed
    ];
    PYTHONHOME = "${pkgs.python311Full}";
    PYTHONPATH = "${pkgs.python311Full}/lib/python3.11/site-packages";
  };
}