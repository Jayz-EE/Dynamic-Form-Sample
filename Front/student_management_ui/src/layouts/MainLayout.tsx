import {} from 'react-router-dom'
import { Outlet } from 'react-router-dom'
import Sidebar from '../components/Sidebar'
import Header from '../components/Header'

const MainLayout = () => {
  return (
    <div className="flex h-screen bg-gray-100">
        <Sidebar />
        <div className="flex flex-col flex-1">
            <Header />
            <main className="flex-1 p-4 overflow-y-auto">
                <Outlet />
            </main>
        </div>
    </div>
    )
}
export default MainLayout
