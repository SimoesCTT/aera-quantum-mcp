<!-- mcp-name: io.github.SimoesCTT/aera-quantum-mcp -->

# AERA / CTT Quantum Engine MCP

Quantum circuit simulation for AI agents: statevector simulator (classical simulation, no quantum hardware, no speedup claim) based on Americo's CTT Quantum Engine / AERA work.

Free tier tools included. US$9/month Pro: larger circuits, Grover/phase-estimation presets, hosted runs — [Subscribe US$9/month Pro](https://buy.stripe.com/8x2eV62Yn0dz4Nzc5ZbbG0u)

Run: `python3 server.py` (stdio MCP, zero dependencies). Claude/Cursor config: command `python3`, args `["/path/to/aera-quantum-mcp/server.py"]`.

By Americo Simoes / OLYSSIPO. Support amexsimoes@gmail.com

## Current original

Classical statevector simulation of CTT Quantum Engine / AERA circuits, **up to 10 qubits**. This is simulation on ordinary hardware: no quantum hardware, no quantum speedup claim. Gates: h, x, y, z, s, t, rx, ry, rz, cnot, swap, plus a Bell-state preset, with exact probabilities and sampled counts.

Install: `pip install aera-quantum-mcp` or `uvx aera-quantum-mcp` (PyPI), or run `python3 server.py` from a clone. Stdio MCP, zero dependencies.
