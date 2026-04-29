class OghamChat < Formula
  desc "Minimal in-terminal chat app built with Textual"
  homepage "https://github.com/JRiggles/ogham-chat"
  url "https://github.com/JRiggles/ogham-chat/archive/refs/tags/v0.1.0-beta.2.tar.gz"
  sha256 "c41ef93125c5b0541c6ffe25c82535a58ecc558dcd6402db3fb3906cec9b3b69"
  license "MIT"
  head "https://github.com/JRiggles/ogham-chat.git", branch: "main"

  depends_on "python@3.12"

  def install
    python = Formula["python@3.12"].opt_bin/"python3.12"

    system python, "-m", "venv", libexec
    system libexec/"bin/pip", "install", "--upgrade", "pip"
    system libexec/"bin/pip", "install", buildpath

    bin.install_symlink libexec/"bin/ogham"
  end

  test do
    output = shell_output("#{bin}/ogham --help")
    # assert_match "host", output
    # assert_match "join", output
    assert_match "relay", output
  end
end
