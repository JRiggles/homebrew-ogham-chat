class OghamChat < Formula
  desc "Minimal in-terminal chat app built with Textual"
  homepage "https://github.com/JRiggles/ogham-chat"
  url "https://codeload.github.com/JRiggles/ogham-chat/tar.gz/refs/tags/v0.1.0-beta.1"
  sha256 "a5c1dfb881340435ff0a609698c2f2e240696f2f07585948ecd3d029b4665080"
  version "0.1.0-beta.1"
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
