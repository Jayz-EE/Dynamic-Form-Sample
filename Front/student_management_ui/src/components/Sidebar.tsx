import { NavLink } from "react-router-dom"

function Sidebar() {
  return (
    <aside className="w-64 bg-white border-r">
      <div className="p-4 text-xl font-bold border-b">Student Management</div>
      <nav className="p-4">
        <ul className="space-y-2">
            <li>
                <NavLink to="/dashboard" className={({ isActive }) => isActive ? 'block p-2 bg-blue-500 text-white rounded' : 'block p-2 text-gray-700 hover:bg-gray-200 rounded'}>
                    Dashboard
                </NavLink>
            </li>
        </ul>
      </nav>
    </aside>
  )
}

export default Sidebar