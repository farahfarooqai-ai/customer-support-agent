import "./globals.css";

export const metadata = {
  title: "Customer Support",
  description: "AI Customer Support Agent",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}