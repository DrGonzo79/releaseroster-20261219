import type {Metadata} from "next";
import "./globals.css";
export const metadata: Metadata={title:"ReleaseRoster — event consent control",description:"Collect, verify, and export consent for every person on a shoot."};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body>{children}</body></html>}
