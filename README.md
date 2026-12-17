# NDSF Sealog Scripts

This repository contains scripts that customize the data feeds presented by the NDSF Sealog instances used by the ROV *Jason* and HOV *Alvin*.

The scripts were originally developed by the authors of the Sealog project, and have been customized or rewritten for the NDSF vehicles.

## Configuration

The scripts read connection settings from environment variables:

- `SEALOG_API_URL` (default: `http://localhost:8000/sealog-server`)
- `SEALOG_WS_URL` (default: `ws://localhost:8000/ws`)
- `SEALOG_TOKEN` (default: empty)
