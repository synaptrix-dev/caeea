# ESP8266 UART Driver Review

## Scope and evidence

This implementation provides a portable buffered UART driver and an ESP8266
Arduino adapter dedicated to UART0. The UART demo is a nonblocking echo loop.
It does not alter the existing LED, GPIO or digital-input implementation.

Hardware facts below distinguish chip documentation (C3), framework/build
configuration (C4), and unresolved board/runtime assumptions (C5). No UART
upload or physical communication test was performed (no C1 evidence).

## Architecture and API

- `uart_types.h`: data width, parity, stop-bit, configuration and status types.
- `uart_interface.h`: hardware-independent adapter contract.
- `uart_driver.h` / `uart_driver.cpp`: fixed TX/RX rings, lifecycle, queue
  operations, bounded service, partial transfer handling and overflow report.
- `esp8266_uart_adapter.h` / `esp8266_uart_adapter.cpp`: Arduino
  `HardwareSerial` UART0 mapping and framework calls.
- `uart_demo.cpp`: 115200 baud, 8-N-1 echo example. It emits no diagnostic text
  to the UART being used for data.
- `platformio_uart_demo.ini`: isolated `uart_demo` PlatformIO environment.

The generic driver APIs are:

- `initialize(configuration)`: validates configuration, initializes the
  adapter and resets queues. Reinitializing first deinitializes the current
  adapter; a failed deinitialization preserves the current driver state.
- `deinitialize()`: safely stops an active adapter and clears queued data;
  deinitializing an already stopped driver succeeds.
- `write(data, length, written)`: enqueues as many bytes as fit. Returns
  `TxBufferFull` when only a prefix was accepted.
- `read(data, length, received)`: removes up to the requested available bytes;
  returns `NoData` for an empty nonzero read. Zero-length operations succeed.
- `service()`: attempts a nonblocking transmit and receives at most 16 bytes.
  Call regularly from the application loop. Returns `RxBufferOverflow` on a
  call that discards newly received bytes.
- `available()` and `txFree()`: report software-ring occupancy/free capacity.
- `hasRxOverflow()`, `rxOverflowCount()`, `clearRxOverflow()`: expose sticky
  overflow state and a saturating dropped-byte count. Clearing resets both.

TX and RX each have a 64-byte ring. A full TX ring rejects additional bytes
without overwriting queued data. When RX is full, the oldest queued bytes are
preserved and new bytes read during service are discarded and counted. The
service receive chunk is 16 bytes, bounding per-call stack use and work.

The driver's two ring arrays consume 128 bytes, plus a 16-byte temporary buffer
on the `service()` stack and object metadata. There are no explicit heap calls,
dynamic containers, RTOS dependencies, DMA abstractions or application-defined
interrupt handlers in these files.

### Framework allocation limitation

Strict whole-stack no-dynamic-allocation cannot be claimed with the selected
Arduino `HardwareSerial` API. In the installed ESP8266 Arduino 3.1.2 core,
`HardwareSerial::begin()` calls `uart_init()`, which allocates a UART control
structure and, for UART0 RX, a software RX buffer with `malloc()`. The default
RX buffer size is 256 bytes. The adapter checks `operator bool()` after `begin()`
so allocation failure is returned as `AdapterError`, but it cannot remove the
framework's allocation. Avoiding that allocation would require replacing the
selected `HardwareSerial` API with a lower-level UART implementation and owning
its FIFO/interrupt lifecycle; that is outside this implementation.

PlatformIO's RAM number below is linked static RAM and does not include that
runtime heap allocation.

## UART capabilities and restrictions

- C3: ESP8266 UART0 is full duplex; UART1 is transmit-only. UART1 TX uses
  GPIO2, which this project uses for the active-low onboard LED. This driver
  does not expose UART1.
- C3/C4: UART0 default pins are GPIO1/TX (NodeMCU D10) and GPIO3/RX (D9).
  The ESP8266 Arduino core's `HardwareSerial` default UART0 mapping uses those
  pins. No alternate pin routing or flow-control pins are exposed here.
- C3: UART0 can emit boot-time messages. The same UART is used by the board's
  USB-serial programming/debug path, so uploading, serial monitoring, debug
  output and application protocol traffic can interfere. Do not send unrelated
  `Serial` logs while using the demo as a data link.
- C3: the ESP8266EX datasheet reports UART transfer speed up to 115200 x 40
  (4.5 Mbps), §4.6, printed p. 15.
- C4: installed core `HardwareSerial.h` declares all 5-8 data-bit combinations
  with no/even/odd parity and one/two stop bits. The adapter maps those formats
  to the framework's `SerialConfig` constants.
- C4: the installed core computes the UART divisor from an 80 MHz UART clock;
  its divisor field is 20 bits. The adapter accepts 77 through 4,500,000 baud.
  The lower bound is derived from that core divisor range; the upper bound uses
  the datasheet's documented maximum. Actual link accuracy still depends on
  clock/divisor quantization and the peer's settings.
- C4: the core API provides `availableForWrite()`, raw buffer `read()`,
  `begin()` and `end()`. The adapter does not call `flush()` or use the
  potentially yielding `available()` path. The core itself uses its UART RX
  interrupt internally; this implementation adds no custom interrupt layer.
- C5: actual signal quality, board header loading, USB-serial behavior during
  application traffic and interoperability with a peer have not been measured
  on this exact NodeMCU V3 board revision.

UART hardware and pin references: `ESP8266_Peripheral_Reference.md`,
`PERIPHERAL_COMPATIBILITY.md`, and `GPIO_PIN_MAPPING.md`; ESP8266EX datasheet
§4.6, printed p. 15; ESP8266 Technical Reference §11.4, printed pp. 82-87.
The Technical Reference is distinct from the datasheet.

## Host tests

`test/uart_driver_test.cpp` uses a deterministic fake interface. It covers:

- Successful and failed initialization, invalid baud/data/parity/stop settings.
- TX/RX ring empty/full behavior, partial reads/writes and wraparound ordering.
- RX overflow status, sticky flag, dropped-byte count and clear behavior.
- Repeated initialization, deinitialization, and failed deinitialization.
- Adapter transmit/receive errors and invalid adapter-reported lengths.
- Null pointers, zero-length operations and uninitialized operations.

Command:

```sh
g++ -std=c++11 -Wall -Wextra -Werror -Iinclude \
  src/uart_driver.cpp test/uart_driver_test.cpp -o /tmp/ccp_uart_driver_test
/tmp/ccp_uart_driver_test
```

Result: passed. Existing GPIO and digital-input host suites were also compiled
and passed with the same warning flags.

## Build results

Builds used PlatformIO Core 6.2.0, Espressif8266 platform 4.2.1, Arduino core
3.1.2, board target `nodemcuv2` (80 MHz, 4 MB configured flash). RAM is reported
against 81,920 bytes and flash against 1,044,464 bytes.

| Target | Configuration | RAM | Flash | Result |
|---|---|---:|---:|---|
| LED blinker | `platformio.ini`, `led_blink` | 28,120 B | 261,639 B | Passed |
| GPIO demo | `platformio.ini`, `gpio_demo` | 28,144 B | 262,479 B | Passed |
| Digital input demo | `platformio_input_demo.ini`, `input_demo` | 28,172 B | 262,819 B | Passed |
| UART demo | `platformio_uart_demo.ini`, `uart_demo` | 28,248 B | 266,431 B | Passed |

Compared with the GPIO demo, the UART demo reports +104 bytes static RAM and
+3,952 bytes flash. Compared with the LED blinker, it reports +128 bytes static
RAM and +4,792 bytes flash. These are whole-image static build deltas, not an
isolated measurement of the driver object, and they exclude UART runtime heap
allocations described above.

All builds emitted two existing Python `SyntaxWarning`s from the installed
framework image converter (`elf2bin.py`, invalid escape sequence `\\s`); no
firmware compilation warnings or errors were reported.

## Validation status and known limitations

- Source inspection: completed for project abstractions, board knowledge base
  and installed Arduino core APIs/implementation.
- Software verification: UART fake-adapter tests passed; existing GPIO and
  digital-input host tests passed.
- Compilation: all four requested PlatformIO targets passed.
- Firmware upload: not performed.
- Physical UART peer test: not performed.
- UART0 is single-instance shared hardware. Other code using global `Serial`
  can conflict with this adapter.
- The 64-byte software rings are small by design. Applications must service
  often enough for their baud rate and traffic burst size; no flow control is
  implemented.
- RX overflow is observable but cannot be prevented if the application does
  not service/read quickly enough. Hardware overrun/framing status is not
  currently surfaced through the generic API.
- Whole-stack no-allocation behavior remains unmet because the selected
  framework's `HardwareSerial` allocates internally at runtime.